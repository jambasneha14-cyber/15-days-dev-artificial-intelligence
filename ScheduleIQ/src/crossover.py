"""Uniform crossover aligned by session key."""


def cross(a, b, rng):
    return {k: a[k] if rng.random() < 0.5 else b[k] for k in a}
