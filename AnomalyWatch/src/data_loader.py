"""Check raw UCI records without changing the source file."""

import pandas as pd
import numpy as np
from pathlib import Path

FILE = Path(__file__).resolve().parents[1] / "data/raw/ai4i2020.csv"
FEATURES = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]
FLAGS = ["Machine failure", "TWF", "HDF", "PWF", "OSF", "RNF"]


def load(path=FILE):
    df = pd.read_csv(path)
    if df.empty or set(["UDI", "Product ID", "Type"] + FEATURES + FLAGS) - set(df):
        raise ValueError("Expected all 14 AI4I fields.")
    df[FEATURES] = df[FEATURES].apply(pd.to_numeric, errors="raise")
    if (
        not df.UDI.is_unique
        or not df[FLAGS].isin([0, 1]).all().all()
        or np.isinf(df[FEATURES]).any().any()
        or df[FEATURES].isna().all().any()
    ):
        raise ValueError("Check identifiers, sensors and failure codes.")
    return df
