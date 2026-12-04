"""Pemeriksaan kualitas data hasil cleaning C2 untuk dataset Spotify."""
import pandas as pd

REQUIRED_COLUMNS = [
    "track_id", "track_name", "track_artist", "track_album_name",
    "track_popularity", "playlist_id", "playlist_genre", "playlist_subgenre",
    "danceability", "energy", "key", "loudness", "mode", "speechiness",
    "acousticness", "instrumentalness", "liveness", "valence", "tempo",
    "duration_ms", "track_album_release_date",
]
NUMERIC_COLUMNS = [
    "track_popularity", "danceability", "energy", "loudness", "speechiness",
    "acousticness", "instrumentalness", "liveness", "valence", "tempo", "duration_ms",
]
BOUNDED_01_COLUMNS = [
    "danceability", "energy", "speechiness", "acousticness",
    "instrumentalness", "liveness", "valence",
]
META_COLUMNS = ["track_name", "track_artist", "track_album_name"]
COMPOSITE_KEY = ["track_id", "playlist_id", "playlist_genre"]


def validate_c2_output(df, audio_zero_cols=None):
    """Kembalikan tabel pemeriksaan ringkas dengan status PASS/FAIL.

    Pemeriksaan ini reusable dan melengkapi pemeriksaan rinci di Notebook 04.
    """
    checks = []

    def add(check_id, category, description, condition, actual, criterion, violations=0):
        checks.append({
            "check_id": check_id,
            "category": category,
            "description": description,
            "status": "PASS" if bool(condition) else "FAIL",
            "actual": str(actual),
            "criterion": criterion,
            "violations": int(violations),
        })

    missing_cols = sorted(set(REQUIRED_COLUMNS) - set(df.columns))
    add("V01", "Schema", "Kolom wajib tersedia", not missing_cols,
        f"Kolom hilang: {missing_cols}", "Semua kolom wajib tersedia", len(missing_cols))

    if not missing_cols:
        missing_meta = int(df[META_COLUMNS].isna().any(axis=1).sum())
        add("V02", "Completeness", "Metadata inti tidak missing", missing_meta == 0,
            f"{missing_meta} baris metadata kosong", "0 baris", missing_meta)

        not_numeric = [c for c in NUMERIC_COLUMNS if not pd.api.types.is_numeric_dtype(df[c])]
        add("V03", "Data type", "Kolom numerik memiliki dtype numerik", not not_numeric,
            f"Kolom tidak numerik: {not_numeric}", "Semua kolom numerik bertipe number", len(not_numeric))

        domain_bad = {
            c: int((~df[c].between(0, 1) | df[c].isna()).sum())
            for c in BOUNDED_01_COLUMNS
        }
        domain_total = sum(domain_bad.values())
        add("V04", "Domain", "Fitur audio berada pada rentang [0, 1]", domain_total == 0,
            domain_bad, "0 nilai di luar rentang atau missing", domain_total)

        pop_bad = int((~df["track_popularity"].between(0, 100) |
                       df["track_popularity"].isna()).sum())
        add("V05", "Domain", "Popularitas berada pada rentang 0-100", pop_bad == 0,
            f"{pop_bad} nilai tidak valid", "0 nilai tidak valid", pop_bad)

        audio_cols = audio_zero_cols or [
            "danceability", "speechiness", "acousticness", "instrumentalness",
            "liveness", "valence", "tempo",
        ]
        audio_cols = [c for c in audio_cols if c in df.columns]
        audio_bad = int((df[audio_cols] == 0).all(axis=1).sum()) if audio_cols else 0
        add("V06", "Domain", "Baris kegagalan ekstraksi audio sudah ditangani", audio_bad == 0,
            f"{audio_bad} baris seluruh fitur audio utama bernilai 0", "0 baris", audio_bad)

        duplicate_key = int(df.duplicated(COMPOSITE_KEY).sum())
        add("V07", "Uniqueness", "Kunci komposit track-playlist-genre unik", duplicate_key == 0,
            f"{duplicate_key} duplikasi", "0 duplikasi", duplicate_key)

        if "popularity_zero" in df.columns:
            mismatch = int((df["popularity_zero"].astype(bool) != df["track_popularity"].eq(0)).sum())
            add("V08", "Derived consistency", "Flag popularity_zero konsisten", mismatch == 0,
                f"{mismatch} ketidaksesuaian", "0 ketidaksesuaian", mismatch)

        if "track_album_release_date" in df.columns:
            is_datetime = pd.api.types.is_datetime64_any_dtype(df["track_album_release_date"])
            add("V09", "Data type", "Tanggal rilis bertipe datetime", is_datetime,
                str(df["track_album_release_date"].dtype), "datetime64", 0 if is_datetime else 1)

    return pd.DataFrame(checks)


def quality_profile(data, label):
    """Ringkasan kualitas dataset sebelum/sesudah cleaning."""
    meta_cols_exist = all(c in data.columns for c in META_COLUMNS)
    key_cols_exist = all(c in data.columns for c in COMPOSITE_KEY)
    return {
        "Dataset": label,
        "Rows": len(data),
        "Columns": data.shape[1],
        "Missing cells": int(data.isna().sum().sum()),
        "Rows with any missing": int(data.isna().any(axis=1).sum()),
        "Exact duplicate rows": int(data.duplicated().sum()),
        "Duplicate composite keys": int(data.duplicated(COMPOSITE_KEY).sum()) if key_cols_exist else None,
        "Rows with missing core metadata": int(data[META_COLUMNS].isna().any(axis=1).sum()) if meta_cols_exist else None,
    }


def compare_quality(before, after):
    """Buat tabel perbandingan profil kualitas sebelum dan sesudah cleaning."""
    return pd.DataFrame([
        quality_profile(before, "Before cleaning"),
        quality_profile(after, "After cleaning"),
    ])
