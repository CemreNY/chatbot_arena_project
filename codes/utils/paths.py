"""
Central path resolution for the Chatbot Arena project.

All notebooks should import path constants from here, NEVER hard-code
absolute paths. This makes the project portable across machines (local
CPU laptop, Colab, university HPC).

Usage:
    from utils.paths import WORKING, FIG
    df.to_parquet(WORKING / "long_df.parquet")
    plt.savefig(FIG / "win_rate_by_model.png", dpi=200, bbox_inches="tight")
"""
from pathlib import Path

# Project root = two levels up from this file
# (this file lives at codes/utils/paths.py, project root is two parents up)
PROJECT_ROOT: Path = Path(__file__).resolve().parents[2]

RAW: Path = PROJECT_ROOT / "rawdata"
WORKING: Path = PROJECT_ROOT / "workingdata"
TEMP: Path = PROJECT_ROOT / "tempdata"
FIG: Path = PROJECT_ROOT / "figures"
TAB: Path = PROJECT_ROOT / "tables"
LOG: Path = PROJECT_ROOT / "log"
DOCS: Path = PROJECT_ROOT / "documents"

# Ensure all output dirs exist on import (rawdata is also created so
# load_dataset cache lookups don't fail)
for _p in (RAW, WORKING, TEMP, FIG, TAB, LOG, DOCS):
    _p.mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    print(f"PROJECT_ROOT = {PROJECT_ROOT}")
    for name, p in {
        "RAW": RAW,
        "WORKING": WORKING,
        "TEMP": TEMP,
        "FIG": FIG,
        "TAB": TAB,
        "LOG": LOG,
        "DOCS": DOCS,
    }.items():
        print(f"  {name:<8} -> {p}  (exists: {p.exists()})")
