def perform_eda(df):
    route_delay = df.groupby('route')['delay_minutes'].mean().sort_values(ascending=False)
    aircraft_load = df.groupby('aircraft_type')['load_factor'].mean()
    route_revenue = df.groupby('route')['revenue'].sum().sort_values(ascending=False)
    delay_distribution = df['delay_category'].value_counts()

    return route_delay, aircraft_load, route_revenue, delay_distribution