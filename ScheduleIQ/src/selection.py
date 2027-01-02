"""Tournament selection on scored candidates."""


def select(ranked, rng):
    return max(rng.sample(ranked, 3), key=lambda x: x[0])[1]
