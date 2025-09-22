import pandas as pd

def prepare_for_tableau(results_list):
    rows = []
    for r in results_list:
        base = {'profit': r.get('profit'), 'revenue': r.get('revenue'), 'cost': r.get('cost')}
        for i, stop in enumerate(r.get('sequence', [])):
            row = base.copy()
            row.update({
                'stop_index': i,
                'port_id': stop['port_id'],
                'days': stop['days'],
                'port_fee': stop.get('port_fee_override') or stop.get('port_fee', 0)
            })
            rows.append(row)
    df = pd.DataFrame(rows)
    return df
