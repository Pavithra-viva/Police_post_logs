import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

# ==================== DB CONNECTION ====================
engine = create_engine(
    "postgresql://postgres:Python123456789@localhost:5432/traffic_logs"
)

@st.cache_data
def load_data():
    return pd.read_sql("SELECT * FROM police_traffic_logs", engine)

df = load_data()

# ==================== TITLE ====================
st.title("🚓 SecureCheck Police Traffic Dashboard")
st.markdown("---")

# ==================== LATEST RECORDS ====================
st.subheader("📌 Latest 10 Traffic Stops")
st.dataframe(
    df.sort_values(["stop_date", "stop_time"], ascending=False).head(10)
)
st.markdown("---")

# ==================== FILTERS ====================
st.subheader("🔍 Filters")

country_list = ["All"] + sorted(df["country_name"].dropna().unique())
country = st.selectbox("Select Country", country_list)

violation_list = ["All"] + sorted(
    df["violation"].dropna().unique()
    if country == "All"
    else df[df["country_name"] == country]["violation"].dropna().unique()
)
violation = st.selectbox("Select Violation", violation_list)

filtered_df = df.copy()
if country != "All":
    filtered_df = filtered_df[filtered_df["country_name"] == country]
if violation != "All":
    filtered_df = filtered_df[filtered_df["violation"] == violation]

st.subheader("📋 Filtered Traffic Stops")
st.dataframe(filtered_df)
st.markdown("---")

# ==================== METRICS ====================
st.subheader("📊 Summary Metrics")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Stops", len(filtered_df))
c2.metric("Total Arrests", int(filtered_df["is_arrested"].sum()))
c3.metric("Searches", int(filtered_df["search_conducted"].sum()))
c4.metric("Drug Stops", int(filtered_df["drugs_related_stop"].sum()))
st.markdown("---")

# ==================== BASIC CHARTS ====================
st.subheader("📈 Violation Count")
st.bar_chart(filtered_df["violation"].value_counts())

st.subheader("🧑 Gender Distribution")
fig, ax = plt.subplots()
filtered_df["driver_gender"].value_counts().plot.pie(
    autopct="%1.1f%%", ax=ax
)
st.pyplot(fig)
st.markdown("---")

# ==================== ADD NEW POLICE LOG ====================
st.subheader("📝 Add New Police Log")

with st.form("police_log_form"):
    stop_date = st.date_input("Stop Date")
    stop_time = st.time_input("Stop Time")
    country_name = st.selectbox("Country", sorted(df["country_name"].dropna().unique()))
    driver_gender = st.selectbox("Driver Gender", ["Male", "Female"])
    driver_age = st.number_input("Driver Age", min_value=16, max_value=100)
    driver_race = st.selectbox("Driver Race", sorted(df["driver_race"].dropna().unique()))
    violation_form = st.selectbox("Violation", sorted(df["violation"].dropna().unique()))
    search_conducted = st.selectbox("Search Conducted", [True, False])
    search_type = st.selectbox("Search Type", sorted(df["search_type"].dropna().unique()))
    is_arrested = st.selectbox("Arrested", [True, False])
    stop_duration = st.selectbox("Stop Duration", sorted(df["stop_duration"].dropna().unique()))
    drugs_related_stop = st.selectbox("Drug Related Stop", [True, False])
    vehicle_number = st.text_input("Vehicle Number")

    submit = st.form_submit_button("Add Log")

if submit:
    insert_df = pd.DataFrame([{
        "stop_date": stop_date,
        "stop_time": stop_time,
        "country_name": country_name,
        "driver_gender": driver_gender,
        "driver_age": driver_age,
        "driver_race": driver_race,
        "violation": violation_form,
        "search_conducted": search_conducted,
        "search_type": search_type,
        "is_arrested": is_arrested,
        "stop_duration": stop_duration,
        "drugs_related_stop": drugs_related_stop,
        "vehicle_number": vehicle_number
    }])

    insert_df.to_sql("police_traffic_logs", engine, if_exists="append", index=False)
    st.success("✅ Police log added successfully")
    st.cache_data.clear()

st.markdown("---")

# ==================== ADVANCED INSIGHTS ====================
st.subheader("🌟 Advanced Insights (One Selectbox + Run Query)")

analysis_options = [
    "Top 10 Vehicles in Drug-Related Stops",
    "Most Frequently Searched Vehicles",
    "Highest Arrest Rate by Driver Age Group",
    "Gender Distribution by Country",
    "Race & Gender with Highest Search Rate",
    "Most Traffic Stops by Time of Day",
    "Average Stop Duration by Violation",
    "Night Stops vs Arrest Likelihood",
    "Violations Associated with Searches & Arrests",
    "Violations Common Among Drivers <25",
    "Drug-Related Stops by Country",
    "Countries with Most Searches",
    "Yearly Stops & Arrests by Country",
    "Stops by Year, Month & Hour",
    "Violations with High Search & Arrest Rates",
    "Driver Demographics by Country",
    "Top 5 Violations with Highest Arrest Rates"
]

choice = st.selectbox("📊 Select Analysis", analysis_options)

queries = {

    "Top 10 Vehicles in Drug-Related Stops": """
        SELECT vehicle_number, COUNT(*) AS drug_stops
        FROM police_traffic_logs
        WHERE drugs_related_stop = TRUE
        GROUP BY vehicle_number
        ORDER BY drug_stops DESC
        LIMIT 10;
    """,

    "Most Frequently Searched Vehicles": """
        SELECT vehicle_number, COUNT(*) AS searches
        FROM police_traffic_logs
        WHERE search_conducted = TRUE
        GROUP BY vehicle_number
        ORDER BY searches DESC;
    """,

    "Highest Arrest Rate by Driver Age Group": """
        SELECT
            CASE
                WHEN driver_age < 25 THEN '<25'
                WHEN driver_age BETWEEN 25 AND 40 THEN '25-40'
                WHEN driver_age BETWEEN 41 AND 60 THEN '41-60'
                ELSE '60+'
            END AS age_group,
            ROUND(AVG(is_arrested::int) * 100, 2) AS arrest_rate
        FROM police_traffic_logs
        GROUP BY age_group
        ORDER BY arrest_rate DESC;
    """,

    "Gender Distribution by Country": """
        SELECT country_name, driver_gender, COUNT(*) AS total_stops
        FROM police_traffic_logs
        GROUP BY country_name, driver_gender;
    """,

    "Race & Gender with Highest Search Rate": """
        SELECT driver_race, driver_gender,
               ROUND(AVG(search_conducted::int) * 100, 2) AS search_rate
        FROM police_traffic_logs
        GROUP BY driver_race, driver_gender
        ORDER BY search_rate DESC;
    """,

    "Most Traffic Stops by Time of Day": """
        SELECT
            EXTRACT(HOUR FROM stop_time) AS stop_hour,
            COUNT(*) AS stops
        FROM police_traffic_logs
        GROUP BY EXTRACT(HOUR FROM stop_time)
        ORDER BY stops DESC;
    """,

    "Average Stop Duration by Violation": """
        SELECT violation, AVG(stop_duration) AS avg_duration
        FROM police_traffic_logs
        GROUP BY violation;
    """,

    "Night Stops vs Arrest Likelihood": """
        SELECT
            CASE
                WHEN EXTRACT(HOUR FROM stop_time) BETWEEN 20 AND 23
                  OR EXTRACT(HOUR FROM stop_time) BETWEEN 0 AND 5
                THEN 'Night'
                ELSE 'Day'
            END AS period,
            ROUND(AVG(is_arrested::int) * 100, 2) AS arrest_rate
        FROM police_traffic_logs
        GROUP BY period;
    """,

    "Violations Associated with Searches & Arrests": """
        SELECT violation,
               SUM(search_conducted::int) AS searches,
               SUM(is_arrested::int) AS arrests
        FROM police_traffic_logs
        GROUP BY violation;
    """,

    "Violations Common Among Drivers <25": """
        SELECT violation, COUNT(*) AS total
        FROM police_traffic_logs
        WHERE driver_age < 25
        GROUP BY violation
        ORDER BY total DESC;
    """,

    "Drug-Related Stops by Country": """
        SELECT country_name, COUNT(*) AS drug_stops
        FROM police_traffic_logs
        WHERE drugs_related_stop = TRUE
        GROUP BY country_name
        ORDER BY drug_stops DESC;
    """,

    "Countries with Most Searches": """
        SELECT country_name, COUNT(*) AS searches
        FROM police_traffic_logs
        WHERE search_conducted = TRUE
        GROUP BY country_name
        ORDER BY searches DESC;
    """,

    "Yearly Stops & Arrests by Country": """
        SELECT country_name,
               EXTRACT(YEAR FROM stop_date) AS year,
               COUNT(*) AS total_stops,
               SUM(is_arrested::int) AS arrests
        FROM police_traffic_logs
        GROUP BY country_name, year;
    """,

    "Stops by Year, Month & Hour": """
        SELECT
            EXTRACT(YEAR FROM stop_date) AS year,
            EXTRACT(MONTH FROM stop_date) AS month,
            EXTRACT(HOUR FROM stop_time) AS hour,
            COUNT(*) AS stops
        FROM police_traffic_logs
        GROUP BY year, month, hour;
    """,

    "Violations with High Search & Arrest Rates": """
        SELECT violation,
               ROUND(AVG(search_conducted::int) * 100, 2) AS search_rate,
               ROUND(AVG(is_arrested::int) * 100, 2) AS arrest_rate
        FROM police_traffic_logs
        GROUP BY violation
        ORDER BY arrest_rate DESC;
    """,

    "Driver Demographics by Country": """
        SELECT country_name, driver_gender, driver_race,
               ROUND(AVG(driver_age), 1) AS avg_age
        FROM police_traffic_logs
        GROUP BY country_name, driver_gender, driver_race;
    """,

    "Top 5 Violations with Highest Arrest Rates": """
        SELECT violation,
               ROUND(AVG(is_arrested::int) * 100, 2) AS arrest_rate
        FROM police_traffic_logs
        GROUP BY violation
        ORDER BY arrest_rate DESC
        LIMIT 5;
    """
}

if st.button("▶ Run Query"):
    result = pd.read_sql(queries[choice], engine)
    st.dataframe(result)
