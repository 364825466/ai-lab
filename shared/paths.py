"""Common paths for data and module assets."""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
SAMPLES_DIR = DATA_DIR / "samples"
MODULES_DIR = ROOT_DIR / "modules"
NOTEBOOKS_DIR = ROOT_DIR / "notebooks"
