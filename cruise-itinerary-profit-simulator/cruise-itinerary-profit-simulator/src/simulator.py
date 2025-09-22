from .data_loader import load_ports, load_seasonality, load_ship_profile
from .model import itinerary_profit

def build_example_itinerary():
    return [
        {'port_id': 1, 'days': 1, 'month': 7, 'port_fee_override': 80000},
        {'port_id': 2, 'days': 1, 'month': 7, 'port_fee_override': 20000},
        {'port_id': 3, 'days': 1, 'month': 7, 'port_fee_override': 15000},
    ]

def run_single_scenario():
    ports = load_ports()
    season = load_seasonality()
    ship = load_ship_profile()

    itin = build_example_itinerary()
    res = itinerary_profit(ship, itin, season)
    return res
