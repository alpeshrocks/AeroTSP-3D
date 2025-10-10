import typer
from typing import Optional
from .io.loader import load_coords_csv, save_route_csv
from .viz.plot3d import plot_route_3d
from .solvers.ga.ga import GASolver, GAConfig
from .solvers.sa import SASolver
import pandas as pd

app = typer.Typer(help="AeroTSP-3D CLI")

@app.command()
def run(
    coords: str = typer.Option(..., "--coords"),
    algo: str = typer.Option("ga", "--algo"),
    pop: int = 200, gens: int = 800, elite_frac: float = 0.05,
    mutation_rate: float = 0.2, tournament_size: int = 5, patience: int = 80,
    local_search_frac: float = 0.3, mutation_kind: str = "swap", seed: int = 42,
    out: Optional[str] = typer.Option(None, "--out"),
):
    C = load_coords_csv(coords)
    if algo == "ga":
        cfg = GAConfig(pop=pop, gens=gens, elite_frac=elite_frac, mutation_rate=mutation_rate,
                       tournament_size=tournament_size, patience=patience,
                       local_search_frac=local_search_frac, seed=seed, mutation_kind=mutation_kind)
        solver = GASolver(C, cfg); route, length = solver.evolve()
    else:
        solver = SASolver(C, seed=seed); route, length = solver.solve()
    typer.echo(f"Best length: {length:.4f}")
    if out: save_route_csv(route, out); typer.echo(f"Saved route to {out}")

@app.command()
def viz(coords: str = typer.Option(..., "--coords"),
        route: str = typer.Option(..., "--route"),
        out: Optional[str] = typer.Option(None, "--out")):
    C = load_coords_csv(coords)
    df = pd.read_csv(route); r = df["node"].tolist()
    html = plot_route_3d(C, r, out_html=out or "plot.html")
    typer.echo(f"Saved plot to {html}")

if __name__ == "__main__":
    app()
