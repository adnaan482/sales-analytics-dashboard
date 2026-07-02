# Sales Analytics Dashboard 📊

An interactive, visually stunning, multi-page data science project designed for tracking sales performance, analyzing customer segments, and forecasting future sales. 

## Features
- **Executive Summary / KPI Overview**: High-level sales, profits, quantity sold, and average order value metrics with trend indicators.
- **Sales Performance Analytics**: Detailed interactive Plotly charts showing sales by product category, sub-category, time series trends, and geographic region.
- **Customer Insights**: Deep dive into customer segments, purchase behavior, and regional distributions.
- **Sales Forecasting**: A machine learning forecasting page allowing users to predict future monthly sales based on historical data.
- **SQL Analysis**: Relational database queries for standard retail aggregates, trends, and segments.

## Project Structure
- `data/`: Contains raw and cleaned/processed datasets.
- `notebooks/`: Jupyter Notebooks for exploratory data analysis (EDA) and prototyping.
- `src/`: Modular code modules for data generation, loading, and machine learning models.
- `sql/`: Database schema definitions and analytical queries.
- `app/`: Streamlit dashboard codebase.

## Setup Instructions

### 1. Prerequisites
- Python 3.9 or higher installed.

### 2. Installation
1. Clone the repository or navigate to the directory:
   ```bash
   cd project
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 3. Generate Data
Run the data generator script to create the synthetic sales dataset:
```bash
python src/generate_data.py
```

### 4. Running the Dashboard
Start the Streamlit application:
```bash
streamlit run app/main.py
```
