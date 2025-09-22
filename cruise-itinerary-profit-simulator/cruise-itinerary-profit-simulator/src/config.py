import pathlib
import yaml

BASE_DIR = pathlib.Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / 'data'

DEFAULTS = {
    'simulation_days': 7,
    'ship_turnaround_hours': 12,
}

def load_yaml(path: str):
    p = pathlib.Path(path)
    if p.exists():
        return yaml.safe_load(p.read_text())
    return {}
