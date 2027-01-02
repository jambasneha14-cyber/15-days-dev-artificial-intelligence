"""Evolve a population with one elite and a fixed generation budget."""

import random, time
import pandas as pd
from .population import place
from .selection import select
from .mutation import mutate
from .crossover import cross
from .constraints import assess
from .fitness import fitness


def evolve(c, size=24, generations=30, rate=0.04, seed=42, progress=None):
    if size < 3 or generations < 1 or not 0 <= rate <= 1:
        raise ValueError("Check population, generations and mutation rate.")
    start = time.perf_counter()
    rng = random.Random(seed)
    pop = [place(c, rng) for _ in range(size)]
    history = []
    for n in range(generations):
        ranked = []
        for plan in pop:
            errors, cost = assess(c, plan)
            ranked.append((fitness(errors, cost), plan, errors, cost))
        best, elite, issues, soft = max(ranked, key=lambda x: x[0])
        history.append(
            dict(
                generation=n + 1,
                best=best,
                average=sum(x[0] for x in ranked) / size,
                hard=len(issues),
                soft=soft,
            )
        )
        if progress:
            progress((n + 1) / generations)
        if n + 1 == generations:
            break
        pop = [elite]
        for _ in range(size - 1):
            child = cross(select(ranked, rng), select(ranked, rng), rng)
            pop.append(place(c, rng, mutate(c, child, rate, rng)))
    return (
        elite,
        issues,
        pd.DataFrame(history).set_index("generation"),
        time.perf_counter() - start,
    )
