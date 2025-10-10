import pandas as pd
from pathlib import Path

def load_coords_csv(path):
    df = pd.read_csv(path)
    lower = {c.lower(): c for c in df.columns}
    for need in ["x","y","z"]:
        if need not in lower:
            raise ValueError("CSV must have x,y,z columns")
    x = df[lower["x"]].astype(float); y = df[lower["y"]].astype(float); z = df[lower["z"]].astype(float)
    return list(zip(x, y, z))

def save_route_csv(route, out_path):
    import pandas as pd
    p = Path(out_path); p.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({"index": range(len(route)), "node": route}).to_csv(p, index=False)
    return str(p)
