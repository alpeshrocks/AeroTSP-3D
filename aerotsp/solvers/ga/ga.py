import random
from dataclasses import dataclass
from ..heuristics import nearest_neighbor, two_opt, tour_length
from ...geometry.distance import distance_matrix_3d
from .selection import tournament
from .crossover import order_crossover
from .mutation import swap_mutation, scramble_mutation

@dataclass
class GAConfig:
    pop: int = 200
    gens: int = 800
    elite_frac: float = 0.05
    mutation_rate: float = 0.2
    tournament_size: int = 5
    patience: int = 80
    local_search_frac: float = 0.3
    seed: int = 42
    mutation_kind: str = "swap"

class GASolver:
    def __init__(self, coords, cfg: GAConfig):
        self.coords = [tuple(map(float, c)) for c in coords]
        self.cfg = cfg
        random.seed(cfg.seed)
        self.D = distance_matrix_3d(self.coords)

    def fitness(self, route):
        return tour_length(route, self.D)

    def init_pop(self):
        n = len(self.coords); base = list(range(n))
        pop = [nearest_neighbor(self.D, seed=self.cfg.seed)]
        for _ in range(self.cfg.pop - 1):
            r = base[:]; random.shuffle(r); pop.append(r)
        return pop

    def mutate(self, r):
        return scramble_mutation(r) if self.cfg.mutation_kind == "scramble" else swap_mutation(r)

    def evolve(self):
        pop = self.init_pop()
        best = min(pop, key=self.fitness); best_len = self.fitness(best)
        no_improve = 0; elite_k = max(1, int(self.cfg.elite_frac * self.cfg.pop))
        for _ in range(self.cfg.gens):
            parents = [tournament(pop, self.fitness, self.cfg.tournament_size) for _ in range(self.cfg.pop)]
            children = []
            for i in range(0, self.cfg.pop, 2):
                p1 = parents[i]; p2 = parents[(i+1) % self.cfg.pop]
                c1 = order_crossover(p1, p2); c2 = order_crossover(p2, p1)
                if random.random() < self.cfg.mutation_rate: c1 = self.mutate(c1)
                if random.random() < self.cfg.mutation_rate: c2 = self.mutate(c2)
                children.extend([c1, c2])
            # local search
            ls = int(self.cfg.local_search_frac * len(children))
            for i in range(ls):
                children[i] = two_opt(children[i], self.D)
            # elitism
            pop_sorted = sorted(pop, key=self.fitness)
            elite = pop_sorted[:elite_k]
            pop = elite + children[:self.cfg.pop - elite_k]
            cand = min(pop, key=self.fitness); cand_len = self.fitness(cand)
            if cand_len + 1e-12 < best_len:
                best, best_len, no_improve = cand, cand_len, 0
            else:
                no_improve += 1
                if no_improve >= self.cfg.patience: break
        return best, float(best_len)
