"""Positive signed scores indicate observations beyond the fitted cutoff."""

import pandas as pd
import numpy as np
from .data_loader import FEATURES
from .preprocessing import sensors


def score(model, df):
    values = -model.decision_function(sensors(df))
    return df.assign(score=values, flag=values > 0)


def inspect(model, values):
    x = np.asarray(values, dtype=float)
    if x.shape != (5,) or not np.isfinite(x).all() or (x < 0).any() or min(x[:2]) <= 0:
        raise ValueError(
            "Use five finite, nonnegative readings and positive Kelvin temperatures."
        )
    return score(model, pd.DataFrame([x], columns=FEATURES))
