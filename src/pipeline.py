"""Pipeline Spotify dari CSV sumber hingga tabel analisis."""
from pathlib import Path

import pandas as pd

from .cleaning import run_c2_pipeline

RAW_PATH = Path("data/raw/spotify_songs.csv")
SOURCE_URL = (
    "https://raw.githubusercontent.com/neni1705/FinalProject_DataWrangling-DS-ITS/"
    "488de37a5a559275194d62baa48812ce69d2307c/"
    "Dataset/Spotify%20Genre%20dataset/spotify_songs.csv"
)
FINAL_PATH = Path("data/processed/spotify_processed.csv")
PLAYLIST_COLUMNS = [
    "track_id", "playlist_id", "playlist_name", "playlist_genre",
    "playlist_subgenre", "playlist_name_norm", "playlist_label_ambiguous",
]


def load_raw(root):
    """Baca salinan sumber lokal, atau unduh langsung dari commit resmi."""
    local_path = root / RAW_PATH
    return pd.read_csv(local_path if local_path.is_file() else SOURCE_URL)


def run_pipeline(raw):
    """Kembalikan data final, tabel lagu, keanggotaan playlist, dan log cleaning."""
    clean, log = run_c2_pipeline(raw)
    clean["release_decade"] = (clean["release_year"] // 10) * 10

    memberships = clean[PLAYLIST_COLUMNS].copy()
    track_columns = ["track_id"] + [
        column for column in clean.columns if column not in PLAYLIST_COLUMNS
    ]
    track_rows = clean[track_columns].drop_duplicates()
    if track_rows["track_id"].duplicated().any():
        raise ValueError("Atribut lagu berbeda untuk track_id yang sama.")
    tracks = track_rows.reset_index(drop=True)
    final = memberships.merge(
        tracks, on="track_id", how="left", validate="many_to_one", indicator=True
    )
    if len(final) != len(clean) or not final["_merge"].eq("both").all():
        raise ValueError("Integrasi mengubah jumlah baris atau meninggalkan lagu tanpa pasangan.")
    return final[clean.columns], tracks, memberships, log
