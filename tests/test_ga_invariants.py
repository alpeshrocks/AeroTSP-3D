from aerotsp.solvers.ga.ga import GASolver, GAConfig
def test_ga_returns_permutation():
    coords = [(i, 0.0, 0.0) for i in range(12)]
    cfg = GAConfig(pop=60, gens=120, seed=123, patience=20, local_search_frac=0.0)
    solver = GASolver(coords, cfg)
    route, length = solver.evolve()
    assert sorted(route) == list(range(len(coords)))
    assert length > 0
