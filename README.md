# 🚓 SecureCheck: Police Traffic Data Dashboard

## 📌 Overview
SecureCheck is an interactive **Traffic Police Data Analysis Dashboard** built using **Python, Streamlit, and PostgreSQL**.  

The application helps analyze traffic stop records and generate meaningful insights such as:
- Arrest patterns
- Search trends
- Violation analysis
- Driver demographics

---

## 🛠️ Tech Stack
- **Python**
- **Pandas**
- **Streamlit**
- **PostgreSQL**
- **SQLAlchemy**
- **Matplotlib**

---

## 📂 Project Files

- `clean_data.py`  
  → Cleans raw traffic dataset by handling missing values and removing empty columns  

- `insert_to_sql.py`  
  → Main Streamlit dashboard with database connection and visualizations  

- `cleaned_traffic_stops.csv`  
  → Final processed dataset used for analysis  

---

## ⚙️ Key Features

### 📊 Dashboard View
- Displays latest traffic stop records  
- Filter by **country** and **violation type**  
- Real-time data updates  

### 📈 Visualizations
- Violation count (bar chart)  
- Driver gender distribution (pie chart)  

### 📊 Summary Metrics
- Total stops  
- Total arrests  
- Searches conducted  
- Drug-related stops  

### 🔍 Advanced SQL Insights
- Top vehicles involved in drug-related stops  
- Arrest rate by driver age group  
- Traffic stops by time of day  
- Country-wise search analysis  
- Violations with high arrest rates  

### 📝 Data Entry
- Add new traffic records using a form  
- Automatically updates database  

---

## 🧹 Data Cleaning Steps
- Removed empty columns  
- Handled missing values:
  - `driver_gender` → "Unknown"  
  - `driver_race` → "Unknown"  
  - `search_type` → "None"  
- Exported cleaned dataset  

---

## ▶️ How to Run the Project

### 1. Install dependencies
```bash
pip install pandas streamlit sqlalchemy psycopg2 matplotlib

2. Setup PostgreSQL
Create database: traffic_logs
Update connection string in code if needed:
postgresql://username:password@localhost:5432/traffic_logs
3. Run application
streamlit run insert_to_sql.py
🎯 Use Case

This project can be used by:

Traffic departments for monitoring stops
Analysts for identifying patterns
Organizations for data-driven decision making

🧠 Learning Outcomes
Data cleaning using Pandas
Database integration using SQLAlchemy
Writing analytical SQL queries
Building interactive dashboards using Streamlit

🚀 Future Improvements
Add authentication system
Deploy dashboard online
Integrate real-time data APIs

🎯 Conclusion
This project demonstrates real-world data analysis and dashboard creation useful for law enforcement analytics.
