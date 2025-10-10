import random
def nearest_neighbor(D, seed=None):
    if seed is not None: random.seed(seed)
    n = D.shape[0]
    un = set(range(n))
    curr = random.randrange(n)
    route = [curr]; un.remove(curr)
    while un:
        nxt = min(un, key=lambda j: D[curr, j])
        route.append(nxt); un.remove(nxt); curr = nxt
    return route

def two_opt(route, D):
    n = len(route)
    improved = True
    best = route[:]
    best_len = tour_length(best, D)
    while improved:
        improved = False
        for i in range(1, n-2):
            for k in range(i+1, n):
                if k - i == 1: 
                    continue
                new_route = best[:i] + best[i:k][::-1] + best[k:]
                new_len = tour_length(new_route, D)
                if new_len + 1e-12 < best_len:
                    best = new_route
                    best_len = new_len
                    improved = True
                    break
            if improved: break
    return best

def tour_length(route, D):
    n = len(route); s = 0.0
    for i in range(n):
        a = route[i]; b = route[(i+1) % n]; s += D[a, b]
    return float(s)
