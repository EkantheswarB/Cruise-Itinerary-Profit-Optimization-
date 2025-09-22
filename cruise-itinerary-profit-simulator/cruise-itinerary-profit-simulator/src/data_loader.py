import pandas as pd
from .config import DATA_DIR

def load_ports(csv_path: str = None):
    path = csv_path or (DATA_DIR / 'ports.csv')
    return pd.read_csv(path)

def load_seasonality(csv_path: str = None):
    path = csv_path or (DATA_DIR / 'tourism_seasonality.csv')
    return pd.read_csv(path)

def load_ship_profile(json_path: str = None):
    import json, pathlib
    path = json_path or (DATA_DIR / 'sample_ship_profile.json')
    p = pathlib.Path(path)
    with p.open('r') as f:
        return json.load(f)
