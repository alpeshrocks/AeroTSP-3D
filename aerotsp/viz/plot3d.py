import plotly.graph_objects as go
def plot_route_3d(coords, route, title="AeroTSP 3D Route", out_html=None):
    xs = [coords[i][0] for i in route] + [coords[route[0]][0]]
    ys = [coords[i][1] for i in route] + [coords[route[0]][1]]
    zs = [coords[i][2] for i in route] + [coords[route[0]][2]]
    scatter = go.Scatter3d(x=[c[0] for c in coords], y=[c[1] for c in coords], z=[c[2] for c in coords],
                           mode="markers", marker=dict(size=4), name="Points")
    line = go.Scatter3d(x=xs, y=ys, z=zs, mode="lines", name="Route")
    fig = go.Figure(data=[scatter, line])
    fig.update_layout(title=title, scene=dict(xaxis_title='X', yaxis_title='Y', zaxis_title='Z'))
    if out_html:
        fig.write_html(out_html, include_plotlyjs="cdn"); return out_html
    return fig
