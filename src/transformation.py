"""Transformasi dan pembuatan fitur untuk dataset Spotify Songs.

Fungsi menerima DataFrame dan mengembalikan salinan baru (tidak mengubah input).
Logika diadaptasi dari Notebook 03, bagian C2.
"""
import numpy as np
import pandas as pd

KEY_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MODE_NAMES = ["minor", "major"]  # kode sumber: 0 = minor, 1 = major


def _norm_spaces(series: pd.Series) -> pd.Series:
    """Menggabungkan whitespace berulang dan menghapus spasi di tepi."""
    return series.str.replace(r"\s+", " ", regex=True).str.strip()


def standardize_text(df: pd.DataFrame) -> pd.DataFrame:
    """Rapikan playlist_name dan buat kolom normalisasi untuk pencocokan."""
    out = df.copy()
    out["playlist_name"] = _norm_spaces(out["playlist_name"])
    out["playlist_name_norm"] = out["playlist_name"].str.casefold()
    out["track_artist_norm"] = _norm_spaces(out["track_artist"]).str.casefold()
    return out


def add_flags(df: pd.DataFrame) -> pd.DataFrame:
    """Tambahkan flag popularitas nol dan lagu mirip lintas track_id.

    Definisi near_duplicate_track mengikuti Notebook 03: judul, artis, dan
    durasi sama, tetapi track_id berbeda. Baris tidak dihapus.
    """
    out = df.copy()
    out["popularity_zero"] = out["track_popularity"] == 0

    tracks = out.drop_duplicates("track_id")[[
        "track_id", "track_name", "track_artist", "duration_ms"
    ]]
    n_ids = tracks.groupby(
        ["track_name", "track_artist", "duration_ms"]
    )["track_id"].transform("nunique")
    duplicate_ids = set(tracks.loc[n_ids > 1, "track_id"])
    out["near_duplicate_track"] = out["track_id"].isin(duplicate_ids)
    return out


def convert_types(df: pd.DataFrame) -> pd.DataFrame:
    """Konversi tanggal, key, mode, genre, dan subgenre sesuai maknanya."""
    out = df.copy()

    raw_date = out["track_album_release_date"].astype(str)
    precision = np.select(
        [
            raw_date.str.fullmatch(r"\d{4}-\d{2}-\d{2}").to_numpy(),
            raw_date.str.fullmatch(r"\d{4}-\d{2}").to_numpy(),
            raw_date.str.fullmatch(r"\d{4}").to_numpy(),
        ],
        ["day", "month", "year"],
        default="unknown",
    )
    out["track_album_release_date"] = pd.to_datetime(
        raw_date, format="mixed", errors="coerce"
    )
    out["release_year"] = out["track_album_release_date"].dt.year.astype("Int64")
    out["release_date_precision"] = pd.Categorical(
        precision, categories=["day", "month", "year"], ordered=True
    )

    out["key"] = pd.Categorical.from_codes(
        out["key"].astype(int), categories=KEY_NAMES, ordered=True
    )
    out["mode"] = pd.Categorical(
        out["mode"].astype(int).map({0: "minor", 1: "major"}),
        categories=MODE_NAMES,
    )
    for column in ("playlist_genre", "playlist_subgenre"):
        out[column] = out[column].astype("category")
    return out
