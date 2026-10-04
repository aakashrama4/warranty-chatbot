import numpy as np
import plotly.express as px


def _json_ready(value):
    if isinstance(value, dict):
        return {key: _json_ready(val) for key, val in value.items()}
    if isinstance(value, list):
        return [_json_ready(item) for item in value]
    if isinstance(value, tuple):
        return [_json_ready(item) for item in value]
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return str(value)


def generate_chart(analysis_result):

    chart_type = analysis_result["type"]
    df = analysis_result["data"]
    x = analysis_result["x"]
    y = analysis_result["y"]
    title = analysis_result["title"]

    if chart_type == "bar":
        fig = px.bar(df, x=x, y=y, title=title)
    elif chart_type == "line":
        fig = px.line(df, x=x, y=y, title=title, markers=True)
    elif chart_type == "pie":
        fig = px.pie(df, names=x, values=y, title=title)
    else:
        fig = px.bar(df, x=x, y=y, title=title)

    fig.update_layout(
        template="plotly_white",
        height=500,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=50, b=30)
    )

    return _json_ready(fig.to_dict())