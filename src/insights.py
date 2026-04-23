def generate_insights(df):
    high_delay_routes = (
        df.groupby('route')['delay_minutes']
        .mean()
        .sort_values(ascending=False)
        .head(3)
    )

    low_load = df[df['load_factor'] < 0.6]

    return high_delay_routes, len(low_load)