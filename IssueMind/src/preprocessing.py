"""Use only visible issue text."""

import re
import pandas as pd


def clean(*fields):
    return " ".join(
        re.findall(r"\w+", " ".join(str(x) for x in fields if pd.notna(x)).casefold())
    )


def texts(frame):
    return [clean(a, b) for a, b in zip(frame.title, frame.description)]
