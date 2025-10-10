import random
def tournament(pop, fitness_fn, k=5):
    cand = random.sample(pop, k)
    return min(cand, key=fitness_fn)
def roulette(pop, fitness_fn):
    fit = [fitness_fn(ind) for ind in pop]
    m = max(fit) + 1e-9
    scores = [m - f for f in fit]
    s = sum(scores) + 1e-9
    r = random.random() * s; c = 0.0
    for ind, sc in zip(pop, scores):
        c += sc
        if c >= r: return ind
    return pop[-1]
def rank_selection(pop, fitness_fn):
    ranked = sorted(pop, key=fitness_fn)
    weights = list(range(1, len(pop)+1)); s = sum(weights); r = random.randint(1, s); c = 0
    for w, ind in zip(weights, ranked):
        c += w
        if c >= r: return ind
    return ranked[-1]
