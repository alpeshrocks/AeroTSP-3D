def tour_length(route, D):
    n = len(route); s = 0.0
    for i in range(n):
        a = route[i]; b = route[(i+1) % n]; s += float(D[a, b])
    return float(s)

def is_permutation(route, n):
    return sorted(route) == list(range(n))

def route_to_edges(route):
    n = len(route)
    return {(route[i], route[(i+1) % n]) for i in range(n)}
