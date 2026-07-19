"""Template adapter for a future second dataset."""

from __future__ import annotations

import pandas as pd


def standardize_second_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Convert the second dataset to the shared schema.

    Replace this placeholder after selecting the external validation dataset.
    """
    raise NotImplementedError(
        "Add the second dataset's column mapping and unit conversions."
    )
