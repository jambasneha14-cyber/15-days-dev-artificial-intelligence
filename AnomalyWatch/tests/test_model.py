import pytest
import numpy as np
from src.anomaly_detector import fit
from src.prediction import score, inspect
from src.data_loader import load, FEATURES

df = load().head(120).copy()
df.loc[0, FEATURES[0]] = np.nan
model = fit(df)


def test_impute():
    assert np.isfinite(score(model, df).score.iloc[0])


def test_model():
    assert model[-1].n_features_in_ == 5


def test_shape():
    assert score(model, df).flag.shape == (120,)


def test_value():
    assert score(model, df).score.std() > 0


def test_input():
    with pytest.raises(ValueError):
        inspect(model, [1, 2, 3, 4, np.inf])
