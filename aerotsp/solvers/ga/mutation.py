import random
def swap_mutation(route):
    a, b = random.sample(range(len(route)), 2)
    r = route[:]; r[a], r[b] = r[b], r[a]; return r
def scramble_mutation(route):
    a, b = sorted(random.sample(range(len(route)), 2))
    seg = route[a:b]; random.shuffle(seg)
    return route[:a] + seg + route[b:]
