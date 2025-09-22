import numpy as np

def estimate_daily_revenue(capacity, avg_ticket_price, occupancy_rate, port_revenue_share=0.9):
    gross = capacity * avg_ticket_price * occupancy_rate
    return gross * port_revenue_share

def estimate_port_costs(port_base_fee, calls_per_itinerary):
    return port_base_fee * calls_per_itinerary

def occupancy_from_demand_multiplier(base_occupancy, multiplier):
    return float(np.clip(base_occupancy * multiplier, 0, 1))

def itinerary_profit(ship_profile, ports_sequence, seasonality_df, costs_overhead_per_day=0):
    capacity = ship_profile['capacity_passengers']
    avg_ticket = ship_profile['average_ticket_price']
    operating_cost_per_day = ship_profile['operating_cost_per_day']
    base_occupancy = 0.85

    total_revenue = 0.0
    total_cost = 0.0
    total_days = 0

    for stop in ports_sequence:
        port_id = stop['port_id']
        days = stop.get('days', 1)
        month = stop.get('month', 7)
        multiplier_row = seasonality_df[(seasonality_df.port_id==port_id) & (seasonality_df.month==month)]
        if multiplier_row.empty:
            multiplier = 1.0
        else:
            multiplier = float(multiplier_row.demand_multiplier.iloc[0])

        occupancy = occupancy_from_demand_multiplier(base_occupancy, multiplier)
        daily_rev = estimate_daily_revenue(capacity, avg_ticket, occupancy)
        port_fee = stop.get('port_fee_override') or stop.get('port_fee', 0)

        total_revenue += daily_rev * days
        total_cost += operating_cost_per_day * days + port_fee
        total_days += days

    total_cost += costs_overhead_per_day * total_days
    profit = total_revenue - total_cost
    return {
        'profit': profit,
        'revenue': total_revenue,
        'cost': total_cost,
        'days': total_days
    }
