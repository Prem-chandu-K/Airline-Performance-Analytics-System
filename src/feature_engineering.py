def engineer_features(df):
    df['route'] = df['origin'] + " - " + df['destination']
    df['load_factor'] = df['passenger_count'] / df['seat_capacity']

    def delay_category(delay):
        if delay <= 5:
            return 'On-Time'
        elif delay <= 30:
            return 'Minor Delay'
        return 'Major Delay'

    df['delay_category'] = df['delay_minutes'].apply(delay_category)

    df['day_type'] = df['flight_date'].dt.dayofweek.apply(
        lambda x: 'Weekend' if x >= 5 else 'Weekday'
    )

    return df