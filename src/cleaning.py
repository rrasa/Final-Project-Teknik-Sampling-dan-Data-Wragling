"""Cleaning pipeline C1/C2 untuk Final Project Data Wrangling Spotify.

Fungsi tidak memodifikasi DataFrame masukan. Pipeline C2 mengembalikan
(df_bersih, log_langkah), sesuai pemanggilan di Notebook 04.
"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from .transformation import standardize_text, add_flags, convert_types

META_COLS = ["track_name", "track_artist", "track_album_name"]
AUDIO_ZERO_COLS = [
    "danceability", "speechiness", "acousticness", "instrumentalness",
    "liveness", "valence", "tempo",
]


def impute_numeric(df, target, method, predictors=None, group=None,
                   n_neighbors=10, clip=True):
    """Imputasi numerik untuk eksperimen C1.

    method: 'mean', 'median_by_group', 'regression', atau 'knn'.
    Model dilatih hanya dari target teramati. Prediktor wajib lengkap.
    """
    if target not in df.columns:
        raise KeyError(f"Kolom target tidak ditemukan: {target}")

    values = df[target].astype(float).copy()
    observed = values.notna()
    if observed.all():
        return values
    if not observed.any():
        raise ValueError(f"Kolom {target} seluruhnya missing, tidak dapat diimputasi.")

    if method == "mean":
        values.loc[~observed] = values.loc[observed].mean()
    elif method == "median_by_group":
        if group is None:
            raise ValueError("Argumen group wajib untuk median_by_group.")
        medians = df.loc[observed].groupby(group, observed=False)[target].median()
        fill_values = df.loc[~observed, group].map(medians)
        values.loc[~observed] = fill_values.fillna(values.loc[observed].median()).to_numpy()
    elif method in ("regression", "knn"):
        if not predictors:
            raise ValueError(f"Argumen predictors wajib untuk {method}.")
        X = df[predictors]
        if X.isna().any().any():
            raise ValueError("Prediktor harus lengkap (tanpa NaN).")
        model = LinearRegression() if method == "regression" else make_pipeline(
            StandardScaler(), KNeighborsRegressor(n_neighbors=n_neighbors)
        )
        model.fit(X.loc[observed], values.loc[observed])
        values.loc[~observed] = model.predict(X.loc[~observed])
    else:
        raise ValueError(f"Metode imputasi tidak dikenal: {method}")

    if clip:
        values = values.clip(
            lower=values.loc[observed].min(), upper=values.loc[observed].max()
        )
    return values


def drop_missing_metadata(df):
    """QI-01: hapus baris yang nama lagu, artis, atau album-nya kosong."""
    missing = df[META_COLS].isna().any(axis=1)
    return df.loc[~missing].copy()


def drop_failed_audio_rows(df):
    """QI-10: hapus baris saat seluruh fitur audio utama bernilai nol."""
    failed = (df[AUDIO_ZERO_COLS] == 0).all(axis=1)
    return df.loc[~failed].copy()


def resolve_duplicates(df):
    """QI-04/QI-21: pilih subgenre dominan per track-playlist-genre.

    Jika jumlah subgenre seri, urutan alfabetis menjadi pemutus seri.
    Flag playlist_label_ambiguous dihitung dari kondisi sebelum deduplikasi.
    """
    out = df.copy()
    out["playlist_label_ambiguous"] = (
        out.groupby("playlist_id")["playlist_subgenre"].transform("nunique") > 1
    )
    out["_sub_rows"] = out.groupby(
        ["playlist_id", "playlist_genre", "playlist_subgenre"]
    )["track_id"].transform("size")
    out = out.sort_values(
        ["_sub_rows", "playlist_subgenre"],
        ascending=[False, True], kind="stable"
    )
    out = out.drop_duplicates(
        ["track_id", "playlist_id", "playlist_genre"], keep="first"
    )
    return out.sort_index().drop(columns="_sub_rows")


def run_c2_pipeline(df_raw):
    """Jalankan C2 berurutan dan kembalikan DataFrame serta log per langkah."""
    steps = [
        ("1. Hapus baris metadata kosong", "QI-01", drop_missing_metadata),
        ("2. Hapus baris audio gagal", "QI-10", drop_failed_audio_rows),
        ("3. Standardisasi teks", "QI-14, QI-15", standardize_text),
        ("4. Selesaikan duplikat subgenre", "QI-04, QI-21", resolve_duplicates),
        ("5. Tandai (flag) kasus valid-tidak-biasa", "QI-06, QI-11", add_flags),
        ("6. Konversi tipe data", "QI-07, QI-08", convert_types),
    ]
    out = df_raw.copy()
    log_rows = []
    for step_name, issue, function in steps:
        before = len(out)
        out = function(out)
        log_rows.append({
            "Langkah": step_name,
            "Issue terkait": issue,
            "Baris sebelum": before,
            "Baris sesudah": len(out),
            "Baris dihapus": before - len(out),
            "Kolom": out.shape[1],
        })
    return out, pd.DataFrame(log_rows)
