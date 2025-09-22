import click
from .simulator import run_single_scenario
from .data_loader import load_ports, load_seasonality, load_ship_profile
from .optimizer import grid_search_optimize

@click.command()
@click.option('--example', is_flag=True, help='Run the example scenario')
@click.option('--optimize', is_flag=True, help='Run a small grid-search optimization (example)')
def main(example, optimize):
    if example:
        res = run_single_scenario()
        print('Example scenario result:')
        print(res)
    elif optimize:
        ports = load_ports().to_dict(orient='records')
        season = load_seasonality()
        ship = load_ship_profile()
        # For demo, pick first 3 ports and attach base fees
        candidates = []
        for p in ports[:3]:
            candidates.append({'port_id': p['port_id'], 'base_fee_per_call': p['base_fee_per_call'], 'month':7})
        best, allr = grid_search_optimize(ship, candidates, season, days_options=[1,2], fee_modifiers=[1.0,0.9])
        print('Best found:')
        print(best)
    else:
        print('Pass --example to run a demo, or --optimize to run a small grid search')

if __name__ == '__main__':
    main()
