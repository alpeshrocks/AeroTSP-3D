import math, random
from .heuristics import nearest_neighbor, tour_length
from ..geometry.distance import distance_matrix_3d

class SASolver:
    def __init__(self, coords, T0=1.0, T_end=1e-3, steps=10000, seed=42):
        self.coords = coords; self.seed = seed
        random.seed(seed)
        self.D = distance_matrix_3d(coords)
        self.T0, self.T_end, self.steps = T0, T_end, steps

    def solve(self):
        curr = nearest_neighbor(self.D, seed=self.seed)
        curr_len = tour_length(curr, self.D)
        best, best_len = curr[:], curr_len
        for t in range(1, self.steps+1):
            T = self.T0 * (self.T_end / self.T0) ** (t / self.steps)
            a, b = sorted(random.sample(range(len(curr)), 2))
            cand = curr[:]; cand[a], cand[b] = cand[b], cand[a]
            from .heuristics import tour_length as tl
            cand_len = tl(cand, self.D)
            if cand_len < curr_len or random.random() < math.exp((curr_len - cand_len) / (T+1e-12)):
                curr, curr_len = cand, cand_len
                if cand_len < best_len: best, best_len = cand, cand_len
        return best, float(best_len)
