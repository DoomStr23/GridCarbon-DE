# GridCarbon-DE

An automated data pipeline that fetches, processes, and visualizes the real-time electricity generation mix and carbon intensity of the German power grid (DE-LU zone).

## Features

This modular Python project is aimed to analyze European energy market data:

**Data Ingestion**: Securely pulls the last 100 days of generation data from the ENTSO-E REST API.

**Data Processing**: Uses pandas to clean NaN values, group complex generation types, resample to hourly intervals, and calculate live gCO2eq/kWh metrics.

**Visualization**: Renders a self-contained, interactive HTML dashboard using plotly.

## Quick Start

**1. Install Dependencies**

```bash
python -m venv venv
.\venv\Scripts\activate  # On Windows
pip install pandas entsoe-py python-dotenv plotly


**2. Add your ENTSO-E API Key**
Create a .env file in the root folder and add your key:

ENTSOE_API_KEY=your_api_key_here


**3. Run the Pipeline**

python main.py

This outputs generation_data.csv and opens dashboard.html in your browser.