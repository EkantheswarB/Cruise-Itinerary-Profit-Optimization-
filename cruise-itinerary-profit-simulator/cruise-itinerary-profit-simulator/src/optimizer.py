from itertools import product
from .model import itinerary_profit

def grid_search_optimize(ship, candidate_ports, season_df, days_options=[1,2,3], fee_modifiers=[1.0,0.9,0.8]):
    best = None
    all_results = []
    for days_combo in product(days_options, repeat=len(candidate_ports)):
        for fee_combo in product(fee_modifiers, repeat=len(candidate_ports)):
            seq = []
            for idx, port in enumerate(candidate_ports):
                seq.append({
                    'port_id': port['port_id'],
                    'days': days_combo[idx],
                    'month': port.get('month', 7),
                    'port_fee_override': port['base_fee_per_call'] * fee_combo[idx]
                })
            out = itinerary_profit(ship, seq, season_df)
            out_record = {
                'sequence': seq,
                'profit': out['profit'],
                'revenue': out['revenue'],
                'cost': out['cost']
            }
            all_results.append(out_record)
            if best is None or out['profit'] > best['profit']:
                best = out_record
    return best, all_results
