import pandas as pd

def clean_flight_data(df):
    df['flight_date'] = pd.to_datetime(df['flight_date'], format="mixed", dayfirst=True)
    df = df[df['origin'] != df['destination']]

    df['delay_minutes'] = df['delay_minutes'].fillna(0)
    df['revenue'] = df['revenue'].fillna(df['revenue'].median())

    df = df.drop_duplicates()

    Q1 = df['delay_minutes'].quantile(0.25)
    Q3 = df['delay_minutes'].quantile(0.75)
    IQR = Q3 - Q1

    df = df[(df['delay_minutes'] >= Q1 - 1.5 * IQR) &
            (df['delay_minutes'] <= Q3 + 1.5 * IQR)]

    return df