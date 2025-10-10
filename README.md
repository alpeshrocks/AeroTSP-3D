# AeroTSP-3D

A complete 3D Traveling Salesman Problem toolkit: clean GA, heuristics (NN, 2-opt), API via FastAPI, CLI, and an interactive Streamlit UI with 3D visualization.

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -e .

# Run CLI (sample data)
aerotsp run --algo ga --coords data/samples/sample_points.csv --gens 300 --pop 150 --seed 42 --out results/best_route.csv

# Visualize
aerotsp viz --coords data/samples/sample_points.csv --route results/best_route.csv --out results/plot.html

# Start API
uvicorn aerotsp.api.main:app --reload --port 8000

# Streamlit UI (optional)
pip install streamlit
streamlit run ui/app.py
```

## Features
- 3D Euclidean TSP
- Heuristics: Nearest Neighbor, 2-opt (memetic GA)
- GA: tournament/rank/roulette, OX, swap/scramble mutation, elitism, early stop
- Deterministic seeds
- CLI (Typer)
- FastAPI server (POST /solve)
- Plotly 3D visualization
- Tests for invariants & distance
