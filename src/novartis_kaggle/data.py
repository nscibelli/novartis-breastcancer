from pathlib import Path

import kagglehub

from novartis_kaggle.config import COMPETITION, RAW


def download_data(path: Path = RAW, force: bool = False) -> Path:
    """Download the competition files into `path`; skip if already present."""
    path.mkdir(parents=True, exist_ok=True)
    if not force and any(p for p in path.iterdir() if p.name != ".gitkeep"):
        return path
    kagglehub.competition_download(COMPETITION, output_dir=str(path), force_download=force)
    return path
