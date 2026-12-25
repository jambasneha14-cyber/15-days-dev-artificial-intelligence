"""Read the catalogue without changing the original CSV."""
from pathlib import Path

import pandas as pd

DATA_FILE = Path(__file__).parent / "data" / "movies.csv"
COLUMNS = {
    "movie_id", "title", "release_year", "genres", "director", "cast",
    "language", "duration", "rating", "vote_count", "description", "country",
}


def validate_dataset(movies):
    """Report problems that would make selection or ranking unreliable."""
    missing = COLUMNS.difference(movies.columns)
    if missing:
        raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
    if movies.empty:
        raise ValueError("The catalogue contains no movies.")
    for column in ("movie_id", "title", "genres", "description"):
        if movies[column].str.strip().eq("").any():
            raise ValueError(f"Empty value in {column}.")
    if not movies["movie_id"].is_unique:
        raise ValueError("Each movie needs a unique ID.")


def load_movies(path=DATA_FILE):
    """Keep IDs as text so a missing optional field cannot change their type."""
    try:
        movies = pd.read_csv(path, dtype=str, keep_default_na=False)
    except pd.errors.EmptyDataError as error:
        raise ValueError("The catalogue is empty.") from error
    if "movie_id" in movies:
        movies["movie_id"] = movies["movie_id"].str.strip()
    validate_dataset(movies)
    return movies
