import sys
from pathlib import Path

import streamlit as st
import plotly.express as px

# app lives in root but the db helper is in src/, so add it to the path
sys.path.append(str(Path(__file__).parent / "src"))
from db import connect, run_query

st.set_page_config(page_title="San José Weather", page_icon="🌦", layout="wide")


@st.cache_data
def load(name):
    con = connect()
    return run_query(con, name)


monthly = load("monthly_avg_temp")
hourly = load("hourly_pattern")
rainiest = load("rainiest_days")
extremes = load("hottest_coldest")
weekend = load("weekend_vs_weekday")
forecast = load("forecast_daily")

st.title("🌦 San José Weather")
st.caption("Weather analysis · San José, Costa Rica · 2 years of hourly data")

# KPIs, all pulled from the queries above so there's no extra SQL here
hottest = extremes[extremes["kind"] == "hottest"].iloc[0]
coldest = extremes[extremes["kind"] == "coldest"].iloc[0]
wettest = rainiest.iloc[0]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Avg temperature", f"{monthly['avg_temp'].mean():.1f} °C")
with c2:
    st.metric("Hottest day", f"{hottest['avg_temp']} °C")
    st.caption(str(hottest["date"]))
with c3:
    st.metric("Coldest day", f"{coldest['avg_temp']} °C")
    st.caption(str(coldest["date"]))
with c4:
    st.metric("Wettest day", f"{wettest['total_rain']} mm")
    st.caption(str(wettest["date"]))

st.divider()

st.subheader("Monthly temperature trend")
fig = px.line(monthly, x="month", y="avg_temp", markers=True,
              labels={"month": "", "avg_temp": "Avg temp (°C)"})
st.plotly_chart(fig, width="stretch")

st.subheader("Daily temperature pattern (24h)")
fig = px.line(hourly, x="hour", y="avg_temp", markers=True,
              labels={"hour": "Hour of day", "avg_temp": "Avg temp (°C)"})
st.plotly_chart(fig, width="stretch")

left, right = st.columns(2)
with left:
    st.subheader("Top 10 rainiest days")
    # treat date as a category so bars stay ordered by rain, not by calendar
    bars = rainiest.copy()
    bars["date"] = bars["date"].astype(str)
    fig = px.bar(bars, x="date", y="total_rain",
                 labels={"date": "", "total_rain": "Rain (mm)"})
    fig.update_xaxes(type="category")
    st.plotly_chart(fig, width="stretch")
with right:
    st.subheader("Weekend vs weekday")
    fig = px.bar(weekend, x="day_type", y="avg_daily_rain", color="day_type",
                 labels={"day_type": "", "avg_daily_rain": "Avg daily rain (mm)"})
    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, width="stretch")

st.divider()

st.subheader("Next 7 days (forecast)")
fig = px.line(forecast, x="date", y="avg_temp", markers=True,
              labels={"date": "", "avg_temp": "Avg temp (°C)"})
st.plotly_chart(fig, width="stretch")
st.dataframe(forecast, width="stretch", hide_index=True)
