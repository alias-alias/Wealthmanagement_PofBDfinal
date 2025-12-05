import streamlit as st
import pandas as pd
import altair as alt
from snowflake.snowpark.context import get_active_session

# ----------------------------------------------------------
# 1. Connect to Snowflake and load cleaned table
# ----------------------------------------------------------
session = get_active_session()

st.title("📊 Multi-Asset Wealth Management Dashboard")
st.caption("Snowflake Streamlit • Asset Classes: US Equities, World Equities, Treasuries, High Yield, Real Estate, Commodities")

df = session.table("ASSETS_CLEAN").to_pandas()
df["DATE"] = pd.to_datetime(df["DATE"])

asset_classes = [
    "US_EQUITIES",
    "WORLD_EQUITIES",
    "US_TREASURIES",
    "HIGH_YIELD",
    "REAL_ESTATE",
    "COMMODITIES"
]

# ----------------------------------------------------------
# 2. Sidebar Filters
# ----------------------------------------------------------
st.sidebar.header("Filters")

asset = st.sidebar.selectbox(
    "Select an asset class", 
    asset_classes,
    format_func=lambda x: x.replace("_", " ").title()
)

min_year = int(df["YEAR"].min())
max_year = int(df["YEAR"].max())

year_range = st.sidebar.slider(
    "Select year range",
    min_year, max_year,
    (min_year, max_year)
)

df_filtered = df[(df["YEAR"] >= year_range[0]) & (df["YEAR"] <= year_range[1])]

# ----------------------------------------------------------
# 3. Chart 1 – Time Series Line Chart
# ----------------------------------------------------------
st.subheader(f"📈 {asset.replace('_',' ')} — Performance Over Time")

chart1 = (
    alt.Chart(df_filtered)
    .mark_line()
    .encode(
        x="DATE:T",
        y=asset + ":Q",
        tooltip=["DATE", asset]
    )
    .properties(height=300, width=800)
)

st.altair_chart(chart1, use_container_width=True)

# ----------------------------------------------------------
# 4. Chart 2 – Annual Averages
# ----------------------------------------------------------
st.subheader(f"📊 {asset.replace('_',' ')} — Annual Average Levels")

annual_avg = df_filtered.groupby("YEAR")[asset].mean().reset_index()

chart2 = (
    alt.Chart(annual_avg)
    .mark_bar()
    .encode(
        x="YEAR:O",
        y=asset + ":Q",
        tooltip=["YEAR", asset]
    )
    .properties(height=300, width=800)
)

st.altair_chart(chart2, use_container_width=True)

# ----------------------------------------------------------
# 5. Chart 3 – Rolling 12-Month Volatility
# ----------------------------------------------------------
st.subheader(f"📉 {asset.replace('_',' ')} — Rolling 12-Month Volatility")

df_vol = df_filtered.sort_values("DATE").copy()
df_vol["ROLLING_STD"] = df_vol[asset].rolling(12).std()

chart3 = (
    alt.Chart(df_vol)
    .mark_line(color="red")
    .encode(
        x="DATE:T",
        y="ROLLING_STD:Q",
        tooltip=["DATE", "ROLLING_STD"]
    )
    .properties(height=300, width=800)
)

st.altair_chart(chart3, use_container_width=True)

# ----------------------------------------------------------
# 6. Chart 4 – Correlation Heatmap
# ----------------------------------------------------------
st.subheader("🔗 Correlation Heatmap Between Asset Classes")

corr = df_filtered[asset_classes].corr().reset_index().melt("index")
corr.columns = ["Asset1", "Asset2", "Correlation"]

chart4 = (
    alt.Chart(corr)
    .mark_rect()
    .encode(
        x="Asset1:O",
        y="Asset2:O",
        color="Correlation:Q",
        tooltip=["Asset1", "Asset2", "Correlation"]
    )
    .properties(height=400)
)

st.altair_chart(chart4, use_container_width=True)

# ----------------------------------------------------------
# 7. Insights
# ----------------------------------------------------------
st.subheader("💡 Wealth Management Insights")

st.markdown(f"""
### Selected Asset Class: **{asset.replace('_',' ')}**

**• Trend Line:** Shows long-term growth patterns  
**• Annual Bars:** Highlights strong vs weak years  
**• Volatility:** Helps measure investment risk  
**• Correlation Matrix:** Identifies diversification opportunities  

This dashboard provides the exact analytics used by Wealth Managers  
to guide client portfolio strategy and risk assessment.
""")
