from src.fitness import fitness


def test_priority():
    assert fitness([], 100000) > fitness(["Room"], 0)


def test_soft():
    assert fitness([], 3) > fitness([], 4)
