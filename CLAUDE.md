# Project Reference: Dash Multi-Page Sales Dashboard

## Overview

A real-time sales analytics dashboard built with Dash, featuring multi-page navigation, live MySQL data fetching, and interactive Plotly visualizations.

## Project Structure

```
dash-multipage/
├── app.py                 # Main entry point, initializes Dash app
├── requirements.txt       # Python dependencies
├── CLAUDE.md              # This reference file
├── pages/                 # Multi-page route components
│   ├── home.py           # Landing page (/)
│   ├── realtimegrid.py   # Grid dashboard (/realtimegrid)
│   └── realtimenew.py    # Analytics dashboard (/realtimenew)
└── shared/
    ├── __init__.py
    └── data.py           # Data layer: MySQL pool + background fetcher
```

## Technology Stack

| Component | Technology | Version |
|-----------|------------|---------|
| Web Framework | Dash | 3.2.0+ |
| Visualization | Plotly Express / Graph Objects | 5.18.0+ |
| Data Processing | Polars | 1.0.0+ |
| Database | MySQL Connector | 8.2.0+ |
| Python | Python | 3.12 |

## Architecture

### Data Flow

```
MySQL "classicmodels" DB
        ↓
Background Thread (1s interval)
        ↓
Global data_store (Polars DataFrames)
        ↓
get_data(key) function
        ↓
Page Callbacks (dcc.Interval triggers)
        ↓
UI Components (charts, tables)
```

### Database Configuration

- **Host**: localhost
- **Database**: classicmodels
- **User**: root
- **Password**: root
- **Pool Size**: 5 connections

### Data Sources (SQL Queries)

| Key | Description | Query Target |
|-----|-------------|--------------|
| `unitSalesByMinute` | Hourly unit sales grouped by minute | Sales aggregation |
| `demandByCategory` | Category demand vs forecast | Demand analysis |
| `topItems` | Top 10 items by units sold today | Product performance |
| `categoryDistribution` | Category-wise sales distribution | Category breakdown |

## Pages

### Home (`pages/home.py`)

- **Route**: `/dashboard/`
- **Purpose**: Landing page with navigation cards
- **Components**: Two clickable cards linking to dashboards

### Real-Time Grid (`pages/realtimegrid.py`)

- **Route**: `/dashboard/realtimegrid`
- **Purpose**: Chart + data table view
- **Components**:
  - Bar chart (unit sales by minute)
  - DataTable (sortable, filterable, paginated)
- **Refresh**: 1-second interval

### Real-Time Analytics (`pages/realtimenew.py`)

- **Route**: `/dashboard/realtimenew`
- **Purpose**: Full analytics dashboard
- **Layout**: 2x2 grid of charts
- **Components**:
  - Bar chart: Unit sales by minute
  - Combo chart: Demand by category (bars + line)
  - Horizontal bar: Top 10 items
  - Pie chart: Category distribution
- **Refresh**: 1-second interval (4 independent callbacks)

## Key Files

### `app.py`

- Initializes Dash with `use_pages=True`
- Sets `url_base_pathname='/dashboard/'`
- Renders persistent header/navbar
- Calls `start_data_fetcher()` on startup
- Runs on `localhost:8050` with debug mode

### `shared/data.py`

- `MySQLConnectionPool`: 5-connection pool
- `data_store`: Global dict holding Polars DataFrames
- `data_fetcher()`: Daemon thread, fetches data every 1s
- `get_data(key)`: Returns DataFrame for given key
- `start_data_fetcher()`: Initializes background thread

## Running the Application

```bash
# Install dependencies
pip install -r requirements.txt

# Ensure MySQL is running with "classicmodels" database

# Start the app
python app.py

# Access at http://localhost:8050/dashboard/
```

## UI Design

- **Theme**: Purple gradient (#667eea → #764ba2)
- **Layout**: Card-based, responsive grids
- **Charts**: Plotly native controls hidden by default
- **Tables**: Sorting, filtering, pagination enabled

## Callbacks Pattern

Each page uses `dcc.Interval` with 1000ms interval to trigger updates:

```python
@callback(
    Output('chart-id', 'figure'),
    Input('interval-component', 'n_intervals')
)
def update_chart(n):
    df = get_data('data_key')
    # Build and return figure
```

## Dependencies

From `requirements.txt`:
- dash>=3.2.0
- plotly>=5.18.0
- polars>=1.0.0
- mysql-connector-python>=8.2.0