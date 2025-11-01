# Boston 311 ETL + Streamlit Dashboard

This project builds an **end-to-end ETL pipeline and interactive dashboard** to analyze **Boston 311 public service requests**.
https://www.kaggle.com/datasets/sandy1112/boston-311
By sandy1112 · Updated 5 years ago
Boston 311
311 service requests -all channels of engagement-2011-2020

About Dataset
Context
311 is an easy-to-remember telephone number that connects you with highly-trained Constituent Service Center representatives who are ready to help you with requests for non-emergency City services and information.
Content

This data set includes all channels of engagement in which a service request is created.

Refer to this link to learn more about BOS:311: https://www.cityofboston.gov/311/
Acknowledgements

This dataset is sourced from city of Boston government. More details can be found from here. Reference Open Data Commons Public Domain Dedication and License (ODC PDDL) for the license of using this dataset.
Usability

Tags
Business
Public Safety
Public Health

It extracts raw CSV data, cleans and transforms it with Python (Pandas), loads it into a SQLite database, and visualizes insights through a Streamlit web app.

---

## Tech Stack

| Component | Tool / Library |
|------------|----------------|
| **Language** | Python 3.11+ |
| **ETL Framework** | Custom Python Scripts (Extract, Transform, Load) |
| **Database** | SQLite |
| **Visualization** | Streamlit + Plotly |
| **Environment** | Virtualenv (`.venv`) |
| **Version Control** | Git + GitHub |


## ETL Pipeline Overview

1. **Extract**  
   - Reads `311_service_requests_2011.csv` from `/data/raw`  
   - Handles encoding and validates file path  

2. **Transform**  
   - Converts date fields to `datetime`  
   - Drops invalid records  
   - Fills missing neighborhoods with `"Unknown"`  
   - Removes duplicates  
   - Calculates resolution time (days)  

3. **Load**  
   - Saves cleaned data to `/data/cleaned/boston_311_cleaned.csv`  
   - Inserts final dataset into `SQLite` database (`data/boston_311.db`)

# Run the full ETL:
# ```bash
python3 src/main.py --input data/raw/311_service_requests_2011.csv --output data/cleaned/boston_311_cleaned.csv

# Streamlit Dashboard: 

# After running the ETL, launch the interactive dashboard:
streamlit run streamlit_app/app.py


# Features:

# Key performance indicators (KPIs)

# Requests per neighborhood

# Average resolution time by neighborhood

# Top 10 most common request types

# Filter by neighborhood

# -Data preview table


### Setup Instructions:

git clone https://github.com/lucas5448/boston-311-etl.git
cd boston-311-etl
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt


# Author
Lucas Iriarte
Data Engineer & Automation Specialist
San Diego, CA
github.com/lucas5448