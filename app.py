import sys
from pathlib import Path

import streamlit as st
import plotly.express as px

# app lives in root but the db helper is in src/, so add it to the path
sys.path.append(str(Path(__file__).parent / "src"))
from db import connect, run_query

st.set_page_config(page_title="San José Weather", page_icon="🌦", layout="wide")

# palette - warm for temperature, sky/cyan for rain, on a deep navy background
TEMP = "#f59e0b"
RAIN = "#38bdf8"
GRID = "rgba(148,163,184,0.15)"

# hide the plotly toolbar - cleaner, more product-like
CHART = {"displayModeBar": False}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [data-testid="stAppViewContainer"], [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* hide default streamlit chrome for a cleaner, app-like look */
#MainMenu, footer, [data-testid="stToolbar"] { visibility: hidden; }
[data-testid="stHeader"] { background: transparent; }

.block-container { padding-top: 2.5rem; padding-bottom: 3rem; max-width: 1200px; }

/* hero header */
.hero { margin-bottom: 0.5rem; }
.hero .eyebrow {
    color: #38bdf8; font-size: 0.8rem; font-weight: 600;
    letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 0.4rem;
}
.hero h1 { font-size: 2.4rem; font-weight: 800; color: #f1f5f9; margin: 0; line-height: 1.1; }
.hero p { color: #94a3b8; font-size: 1rem; margin-top: 0.5rem; }

/* KPI cards */
.kpi-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin: 1.6rem 0 0.5rem; }
@media (max-width: 720px) { .kpi-row { grid-template-columns: repeat(2, 1fr); } }
.kpi {
    background: #1e293b; border: 1px solid #334155; border-radius: 14px;
    padding: 1.1rem 1.25rem; box-shadow: 0 4px 16px rgba(0,0,0,0.25);
}
.kpi-label { color: #94a3b8; font-size: 0.78rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; }
.kpi-value { font-size: 2rem; font-weight: 700; margin: 0.3rem 0 0.1rem; }
.kpi-sub { color: #64748b; font-size: 0.85rem; }

[data-testid="stPlotlyChart"] { margin-bottom: 0.75rem; }
hr { border-color: #1e293b; }
</style>
"""


def style(fig, title, height=340):
    # one place to keep every chart on the same dark, transparent look
    fig.update_layout(
        template="plotly_dark",
        title=dict(text=title, x=0, xanchor="left", font=dict(size=18, color="#f1f5f9")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", size=13, color="#94a3b8"),
        height=height,
        margin=dict(l=10, r=10, t=55, b=10),
        hovermode="x unified",
        hoverlabel=dict(bgcolor="#1e293b", bordercolor="#334155", font=dict(color="#e2e8f0")),
        xaxis=dict(showgrid=False, showspikes=True, spikecolor="#475569",
                   spikethickness=1, spikemode="across", spikedash="dot"),
        yaxis=dict(showgrid=True, gridcolor=GRID, zeroline=False),
    )
    return fig


def temp_area(df, x, xlabel, title, height=340):
    fig = px.area(df, x=x, y="avg_temp",
                  labels={x: xlabel, "avg_temp": "°C"}, color_discrete_sequence=[TEMP])
    fig.update_traces(
        mode="lines", line=dict(width=3, shape="spline"), fill="tozeroy",
        # most of the fill (below the zoomed view) stays transparent, fading up
        # to a soft amber near the line so the gradient reads inside the band
        fillgradient=dict(type="vertical",
                          colorscale=[[0, "rgba(245,158,11,0.0)"],
                                      [0.7, "rgba(245,158,11,0.05)"],
                                      [1, "rgba(245,158,11,0.35)"]]),
        hovertemplate="%{y} °C",
    )
    style(fig, title, height)
    # zoom the y-axis around the data so the line shows its real movement,
    # instead of a flat band squashed at the top of a 0-based axis
    fig.update_yaxes(range=[df["avg_temp"].min() - 1, df["avg_temp"].max() + 1])
    return fig


def kpi(label, value, sub, color):
    return (
        f'<div class="kpi">'
        f'<div class="kpi-label">{label}</div>'
        f'<div class="kpi-value" style="color:{color}">{value}</div>'
        f'<div class="kpi-sub">{sub}</div>'
        f'</div>'
    )


@st.cache_data
def load(name):
    con = connect()
    return run_query(con, name)


st.markdown(CSS, unsafe_allow_html=True)

monthly = load("monthly_avg_temp")
hourly = load("hourly_pattern")
rainiest = load("rainiest_days")
extremes = load("hottest_coldest")
weekend = load("weekend_vs_weekday")
forecast = load("forecast_daily")

st.markdown(
    '<div class="hero">'
    '<div class="eyebrow">🌦 Weather Analytics</div>'
    '<h1>San José Weather</h1>'
    '<p>San José, Costa Rica · 2 years of hourly data · Open-Meteo</p>'
    '</div>',
    unsafe_allow_html=True,
)

# KPIs, all pulled from the queries above so there's no extra SQL here
hottest = extremes[extremes["kind"] == "hottest"].iloc[0]
coldest = extremes[extremes["kind"] == "coldest"].iloc[0]
wettest = rainiest.iloc[0]

cards = [
    kpi("Avg temperature", f"{monthly['avg_temp'].mean():.1f}°C", "2-year mean", RAIN),
    kpi("Hottest day", f"{hottest['avg_temp']}°C", str(hottest["date"])[:10], TEMP),
    kpi("Coldest day", f"{coldest['avg_temp']}°C", str(coldest["date"])[:10], "#60a5fa"),
    kpi("Wettest day", f"{wettest['total_rain']} mm", str(wettest["date"])[:10], "#22d3ee"),
]
st.markdown('<div class="kpi-row">' + "".join(cards) + "</div>", unsafe_allow_html=True)

st.markdown("")

st.plotly_chart(temp_area(monthly, "month", "", "Monthly temperature trend"), width="stretch", config=CHART)

st.plotly_chart(temp_area(hourly, "hour", "Hour of day", "Daily temperature pattern (24h)"),
                width="stretch", config=CHART)

left, right = st.columns(2)
with left:
    # treat date as a category so bars stay ordered by rain, not by calendar
    bars = rainiest.copy()
    bars["date"] = bars["date"].astype(str)
    fig = px.bar(bars, x="date", y="total_rain", labels={"date": "", "total_rain": "mm"},
                 color="total_rain", color_continuous_scale=["#155e75", "#38bdf8"])
    fig.update_xaxes(type="category")
    fig.update_layout(coloraxis_showscale=False)
    fig.update_traces(marker_cornerradius=6, hovertemplate="%{y} mm")
    st.plotly_chart(style(fig, "Top 10 rainiest days"), width="stretch", config=CHART)
with right:
    fig = px.bar(weekend, x="day_type", y="avg_daily_rain",
                 labels={"day_type": "", "avg_daily_rain": "mm"},
                 color="day_type", color_discrete_sequence=[RAIN, "#0ea5e9"])
    fig.update_layout(showlegend=False)
    fig.update_traces(marker_cornerradius=10, hovertemplate="%{y} mm")
    st.plotly_chart(style(fig, "Weekend vs weekday"), width="stretch", config=CHART)

st.divider()

st.markdown('<div class="eyebrow" style="color:#38bdf8;font-weight:600;letter-spacing:0.1em;'
            'text-transform:uppercase;font-size:0.8rem;">Forecast</div>', unsafe_allow_html=True)
fc_temp, fc_rain = st.columns(2)
with fc_temp:
    st.plotly_chart(temp_area(forecast, "date", "", "Next 7 days · temperature"), width="stretch", config=CHART)
with fc_rain:
    fig = px.bar(forecast, x="date", y="total_rain", labels={"date": "", "total_rain": "mm"},
                 color_discrete_sequence=[RAIN])
    fig.update_traces(marker_cornerradius=6, hovertemplate="%{y} mm")
    st.plotly_chart(style(fig, "Next 7 days · rain"), width="stretch", config=CHART)
