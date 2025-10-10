import random
def order_crossover(p1, p2):
    n = len(p1)
    a, b = sorted(random.sample(range(n), 2))
    child = [None]*n
    child[a:b] = p1[a:b]
    fill = [x for x in p2 if x not in child[a:b]]
    idx = 0
    for i in range(n):
        if child[i] is None:
            child[i] = fill[idx]; idx += 1
    return child
