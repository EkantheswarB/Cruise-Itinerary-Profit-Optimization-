# Cruise Itinerary Profit Optimization Simulator

A self-contained GitHub-style project scaffold that simulates cruise itinerary deployment decisions using open-source tourism and port data.

## Quick start

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
2. Populate `data/` with your CSVs (sample files are included) and run the example:
   ```bash
   python -m src.main --example
   ```

## Project structure

```
cruise-itinerary-profit-simulator/
├── README.md
├── requirements.txt
├── data/
│   ├── ports.csv
│   ├── tourism_seasonality.csv
│   └── sample_ship_profile.json
├── sql/
│   └── create_tables.sql
├── src/
│   ├── config.py
│   ├── data_loader.py
│   ├── model.py
│   ├── simulator.py
│   ├── optimizer.py
│   ├── dashboard_prep.py
│   └── main.py
└── tableau/
    └── README-tableau.md
```

MIT License
