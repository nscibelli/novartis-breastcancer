# Novartis Breast Cancer – Kaggle

Competition: https://www.kaggle.com/competitions/novartis-breastcancer

## Setup
```
uv sync
# put your Kaggle API token at ~/.kaggle/kaggle.json (chmod 600), accept the competition rules on kaggle.com
uv run kaggle competitions download -c novartis-breastcancer -p data/raw
unzip data/raw/novartis-breastcancer.zip -d data/raw
uv run jupyter lab
```

## Layout
- `src/novartis_kaggle/` – reusable code (paths in `config.py`)
- `notebooks/` – exploration
- `data/raw`, `data/processed` – gitignored
- `submissions/` – gitignored output CSVs
