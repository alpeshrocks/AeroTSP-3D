from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Literal
from ..solvers.ga.ga import GASolver, GAConfig
from ..solvers.sa import SASolver

app = FastAPI(title="AeroTSP-3D API")

class SolveRequest(BaseModel):
    coords: List[List[float]]
    algo: Literal["ga","sa"] = "ga"
    seed: int = 42
    pop: int = 200; gens: int = 800; elite_frac: float = 0.05
    mutation_rate: float = 0.2; tournament_size: int = 5
    patience: int = 80; local_search_frac: float = 0.3
    mutation_kind: Literal["swap","scramble"] = "swap"
    T0: float = 1.0; T_end: float = 1e-3; steps: int = 10000

class SolveResponse(BaseModel):
    route: List[int]; length: float

@app.post("/solve", response_model=SolveResponse)
def solve(req: SolveRequest):
    if req.algo == "ga":
        cfg = GAConfig(pop=req.pop, gens=req.gens, elite_frac=req.elite_frac,
                       mutation_rate=req.mutation_rate, tournament_size=req.tournament_size,
                       patience=req.patience, local_search_frac=req.local_search_frac,
                       seed=req.seed, mutation_kind=req.mutation_kind)
        solver = GASolver(req.coords, cfg)
        route, length = solver.evolve()
    else:
        solver = SASolver(req.coords, T0=req.T0, T_end=req.T_end, steps=req.steps, seed=req.seed)
        route, length = solver.solve()
    return SolveResponse(route=route, length=length)
