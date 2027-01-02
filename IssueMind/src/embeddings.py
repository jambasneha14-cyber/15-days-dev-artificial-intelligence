"""Keep the two vector spaces explicit and cache repeated corpus transforms."""

from functools import lru_cache
from sklearn.feature_extraction.text import TfidfVectorizer


@lru_cache(maxsize=1)
def mini():
    import os

    os.environ.setdefault("USE_TF", "0")
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2", device="cpu")


@lru_cache(maxsize=4)
def index(corpus, method):
    if method == "TF-IDF":
        encoder = TfidfVectorizer(ngram_range=(1, 2))
        return encoder.fit_transform(corpus), encoder.transform
    if method != "MiniLM":
        raise ValueError("Unknown method")
    encode = mini().encode
    return encode(list(corpus)), encode
