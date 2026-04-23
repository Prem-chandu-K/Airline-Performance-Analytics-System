from sqlalchemy import create_engine
import pandas as pd
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def load_to_db(df):
    connection = os.getenv("DB_CONNECTION")

    if not connection:
        print("No DB connection found. Skipping DB step.")
        return None

    engine = create_engine(connection)

    # Upload data
    df.to_sql(
        name="flight_operations",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("Data uploaded to database.")

    # Check by running a sample query
    query = """
    SELECT route, AVG(delay_minutes) AS avg_delay
    FROM flight_operations
    GROUP BY route
    ORDER BY avg_delay DESC
    LIMIT 5;
    """

    result = pd.read_sql(query, engine)
    return result