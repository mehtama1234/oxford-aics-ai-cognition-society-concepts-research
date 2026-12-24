"""Lab 08: Data-Center Megawatt & Water Growth vs. Grid Interconnection Delay."""


def simulate() -> dict:
    # 5-year projection (2026-2030) for a regional 100 MW baseline AI campus growing 35%/yr
    demand_mw = [round(100.0 * (1.35 ** y), 1) for y in range(5)]
    # Grid interconnection expands linearly at +32 MW/yr after 1-year permitting lag
    grid_mw = [110.0, 110.0, 142.0, 174.0, 206.0]
    shortfall_yr5 = round(max(0.0, demand_mw[-1] - grid_mw[-1]), 1)
    # Direct + indirect cooling water ~1.8 liters per kWh -> annual megaliters at Yr 5 (8760h, 0.75 load factor)
    kwh_yr5 = demand_mw[-1] * 1000.0 * 8760.0 * 0.75
    water_megaliters_yr5 = round((kwh_yr5 * 1.8) / 1_000_000.0, 1)
    # Closed-loop liquid cooling cuts water use by 68%
    closed_loop_water_ml = round(water_megaliters_yr5 * 0.32, 1)

    return {
        "lab_id": "lab08",
        "topic": "Data-Center Electricity & Cooling-Water Demand vs. Grid Buildout Lag",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "year1_demand_mw": demand_mw[0],
            "year5_demand_mw": demand_mw[-1],
            "year5_grid_capacity_mw": grid_mw[-1],
            "year5_power_shortfall_mw": shortfall_yr5,
            "year5_evaporative_water_megaliters": water_megaliters_yr5,
            "year5_closed_loop_water_megaliters": closed_loop_water_ml,
        },
        "takeaway": f"At 35% annual compute growth, regional campus demand hits {demand_mw[-1]} MW by year 5 against {grid_mw[-1]} MW grid supply ({shortfall_yr5} MW shortfall), while closed-loop cooling trims water use from {water_megaliters_yr5} ML to {closed_loop_water_ml} ML.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
