"""Hold back the last fifth of the original sequence."""

from .data_loader import FEATURES


def sensors(df):
    return df[FEATURES]


def split(df):
    cut = int(0.8 * len(df))
    if cut < 2:
        raise ValueError("More records required.")
    return df.iloc[:cut], df.iloc[cut:]
