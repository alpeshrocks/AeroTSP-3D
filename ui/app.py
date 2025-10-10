import streamlit as st, pandas as pd, requests, plotly.graph_objects as go
st.set_page_config(page_title="AeroTSP-3D", layout="wide")
st.title("AeroTSP-3D: Interactive 3D TSP")
st.sidebar.header("Solver Settings")
algo = st.sidebar.selectbox("Algorithm", ["ga","sa"])
seed = st.sidebar.number_input("Seed", 0, 10**9, 42)
uploaded = st.file_uploader("Upload CSV (x,y,z)", type=["csv"])
if uploaded:
    df = pd.read_csv(uploaded)
    df.columns = [c.lower() for c in df.columns]
    if not {"x","y","z"} <= set(df.columns):
        st.error("CSV must include x,y,z columns."); st.stop()
    coords = df[["x","y","z"]].astype(float).values.tolist()
    params = {"algo": algo, "coords": coords, "seed": seed}
    if algo == "ga":
        st.sidebar.subheader("GA Params")
        params.update({
            "pop": st.sidebar.slider("Population", 50, 1000, 200, 50),
            "gens": st.sidebar.slider("Generations", 100, 5000, 800, 100),
            "elite_frac": st.sidebar.slider("Elite fraction", 0.0, 0.3, 0.05, 0.01),
            "mutation_rate": st.sidebar.slider("Mutation rate", 0.0, 1.0, 0.2, 0.01),
            "tournament_size": st.sidebar.slider("Tournament size", 2, 15, 5, 1),
            "patience": st.sidebar.slider("Patience", 10, 500, 80, 10),
            "local_search_frac": st.sidebar.slider("Local search frac", 0.0, 1.0, 0.3, 0.05),
            "mutation_kind": st.sidebar.selectbox("Mutation kind", ["swap","scramble"]),
        })
    else:
        st.sidebar.subheader("SA Params")
        params.update({
            "T0": st.sidebar.number_input("T0", value=1.0),
            "T_end": st.sidebar.number_input("T_end", value=1e-3),
            "steps": st.sidebar.slider("Steps", 1000, 100000, 10000, 1000),
        })
    if st.button("Solve (requires API at localhost:8000)"):
        r = requests.post("http://localhost:8000/solve", json=params, timeout=120)
        r.raise_for_status(); out = r.json(); route = out["route"]
        xs = [coords[i][0] for i in route] + [coords[route[0]][0]]
        ys = [coords[i][1] for i in route] + [coords[route[0]][1]]
        zs = [coords[i][2] for i in route] + [coords[route[0]][2]]
        scatter = go.Scatter3d(x=[c[0] for c in coords], y=[c[1] for c in coords], z=[c[2] for c in coords],
                               mode="markers", marker=dict(size=4), name="Points")
        line = go.Scatter3d(x=xs, y=ys, z=zs, mode="lines", name="Route")
        fig = go.Figure(data=[scatter, line])
        fig.update_layout(title="Optimized 3D Route", scene=dict(xaxis_title='X', yaxis_title='Y', zaxis_title='Z'))
        st.plotly_chart(fig, use_container_width=True)
        st.success(f"Route length: {out.get('length', None):.4f}")
else:
    st.info("Upload a CSV with x,y,z to begin.")
