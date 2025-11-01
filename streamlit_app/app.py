import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# 1. Page Configuration
st.set_page_config(
    page_title="Boston 311 Service Requests Dashboard",
    layout="wide",
    page_icon="A"
)

# 2. Load Data
@st.cache_data
def load_data():
    conn = sqlite3.connect("data/boston_311.db")
    df = pd.read_sql("SELECT * FROM service_requests", conn)
    conn.close()
    return df

df = load_data()

# 3. Header & Intro
st.title("Boston 311 Service Requests Dashboard")
st.markdown(
    """
    Explore **Boston 311 public service requests** — 
    analyze trends, resolution times, and request types across neighborhoods.
    """
)

# 4. KPIs (Key Metrics)
col1, col2, col3 = st.columns(3)
col1.metric("Total Requests", f"{len(df):,}")
col2.metric("Avg Resolution Time (days)", f"{df['resolution_time'].mean():.1f}")
col3.metric("Unique Neighborhoods", df['neighborhood'].nunique())

# 5. Filters
st.sidebar.header("Filters")

neighborhoods = sorted(df['neighborhood'].dropna().unique())
selected_neighborhoods = st.sidebar.multiselect(
    "Select Neighborhood(s):", neighborhoods, default=neighborhoods
)

df_filtered = df[df['neighborhood'].isin(selected_neighborhoods)]

# 6. Charts
st.subheader("Requests per Neighborhood")

# Create chart data safely
req_chart = (
    df_filtered['neighborhood']
    .value_counts()
    .reset_index()
)
req_chart.columns = ['Neighborhood', 'Total Requests']  # force unique names

# Create bar chart
fig1 = px.bar(
    req_chart,
    x='Neighborhood',
    y='Total Requests',
    title="Total Requests by Neighborhood",
    color='Total Requests'
)
st.plotly_chart(fig1, use_container_width=True)




st.subheader("Average Resolution Time by Neighborhood")
res_chart = (
    df_filtered.groupby('neighborhood')['resolution_time']
    .mean()
    .reset_index()
    .rename(columns={'neighborhood': 'Neighborhood', 'resolution_time': 'Avg Resolution (days)'})
)
fig2 = px.bar(res_chart, x='Neighborhood', y='Avg Resolution (days)',
              title="Average Resolution Time (days)", color='Avg Resolution (days)')
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Most Common Request Types")

# Create chart data safely
type_chart = (
    df_filtered['type']
    .value_counts()
    .reset_index()
)
type_chart.columns = ['Request Type', 'Total Requests']  # ensure unique, clean names
type_chart = type_chart.head(10)

# Optional debug line (remove after verifying)
# st.write(type_chart.head())

# Create the chart
fig3 = px.bar(
    type_chart,
    x='Request Type',
    y='Total Requests',
    title="Top 10 Most Common Request Types",
    color='Total Requests'
)
st.plotly_chart(fig3, use_container_width=True)


# 7. Data Table
st.subheader("Data Preview")
st.dataframe(df_filtered.head(100))
