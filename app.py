import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------------
# Page Configuration
# ------------------------------
st.set_page_config(
    page_title="Medical Resource Management Dashboard",
    page_icon="🏥",
    layout="wide"
)

# ------------------------------
# Load Dataset
# ------------------------------
df = pd.read_csv("Medical_Resource_Management_Dataset_500.csv")

# ------------------------------
# Title
# ------------------------------
st.title("🏥 Medical Resource Management Dashboard")
st.markdown("### Hospital Resource Analytics")

# ------------------------------
# Sidebar Filters
# ------------------------------
st.sidebar.header("Filter Data")

department = st.sidebar.multiselect(
    "Department",
    options=df["Department"].unique(),
    default=df["Department"].unique()
)

gender = st.sidebar.multiselect(
    "Gender",
    options=df["Gender"].unique(),
    default=df["Gender"].unique()
)

ward = st.sidebar.multiselect(
    "Ward",
    options=df["Ward"].unique(),
    default=df["Ward"].unique()
)

filtered_df = df[
    (df["Department"].isin(department)) &
    (df["Gender"].isin(gender)) &
    (df["Ward"].isin(ward))
]

# ------------------------------
# KPI Cards
# ------------------------------
st.subheader("Dashboard Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Patients", len(filtered_df))

col2.metric("Departments",
            filtered_df["Department"].nunique())

col3.metric("Doctors",
            filtered_df["Doctor"].nunique())

col4.metric("Treatment Cost",
            f"₹{filtered_df['Treatment_Cost'].sum():,.0f}")

st.divider()

# ------------------------------
# Second KPI Row
# ------------------------------
occupied = (filtered_df["Bed_Status"] == "Occupied").sum()
available = (filtered_df["Bed_Status"] == "Available").sum()

col5, col6, col7, col8 = st.columns(4)

col5.metric("Occupied Beds", occupied)

col6.metric("Available Beds", available)

col7.metric("Equipment Available",
            (filtered_df["Equipment_Status"] == "Available").sum())

col8.metric("Equipment In Use",
            (filtered_df["Equipment_Status"] == "In Use").sum())

st.divider()

# ------------------------------
# Charts Row 1
# ------------------------------
c1, c2 = st.columns(2)

with c1:
    dept = filtered_df["Department"].value_counts().reset_index()
    dept.columns = ["Department", "Patients"]

    fig = px.bar(
        dept,
        x="Department",
        y="Patients",
        color="Department",
        title="Patients by Department"
    )
    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.pie(
        filtered_df,
        names="Gender",
        title="Gender Distribution",
        hole=0.5
    )
    st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# Charts Row 2
# ------------------------------
c3, c4 = st.columns(2)

with c3:
    fig = px.pie(
        filtered_df,
        names="Bed_Status",
        title="Bed Occupancy",
        hole=0.5
    )
    st.plotly_chart(fig, use_container_width=True)

with c4:
    equipment = filtered_df["Equipment_Status"].value_counts().reset_index()
    equipment.columns = ["Status", "Count"]

    fig = px.bar(
        equipment,
        x="Status",
        y="Count",
        color="Status",
        title="Equipment Status"
    )

    st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# Charts Row 3
# ------------------------------
c5, c6 = st.columns(2)

with c5:
    fig = px.pie(
        filtered_df,
        names="Insurance",
        title="Insurance Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with c6:
    fig = px.pie(
        filtered_df,
        names="Payment_Status",
        title="Payment Status"
    )

    st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# Charts Row 4
# ------------------------------
c7, c8 = st.columns(2)

with c7:

    cost = filtered_df.groupby("Department")["Treatment_Cost"].sum().reset_index()

    fig = px.bar(
        cost,
        x="Department",
        y="Treatment_Cost",
        color="Department",
        title="Treatment Cost by Department"
    )

    st.plotly_chart(fig, use_container_width=True)

with c8:

    fig = px.pie(
        filtered_df,
        names="Patient_Status",
        title="Patient Status"
    )

    st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# Hospital Stay
# ------------------------------
stay = filtered_df.groupby("Department")["Hospital_Stay"].mean().reset_index()

fig = px.line(
    stay,
    x="Department",
    y="Hospital_Stay",
    markers=True,
    title="Average Hospital Stay"
)

st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# Data Table
# ------------------------------
st.subheader("Patient Records")

st.dataframe(filtered_df, use_container_width=True)

# ------------------------------
# Download Button
# ------------------------------
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data",
    data=csv,
    file_name="Filtered_Medical_Data.csv",
    mime="text/csv"
)