"""Build a standardized participant-day dataset."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from src.standardize.mcphases import standardize_mcphases


def build_dataset(input_path: Path, output_path: Path) -> pd.DataFrame:
    raw = pd.read_csv(input_path)
    standardized = standardize_mcphases(raw)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    standardized.to_csv(output_path, index=False)
    return standardized


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    result = build_dataset(args.input, args.output)
    print(f"Wrote {len(result):,} rows to {args.output}")
