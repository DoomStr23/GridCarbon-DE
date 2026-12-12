import os
import pandas as pd
from entsoe import EntsoePandasClient
from dotenv import load_dotenv


def fetch_entsoe_data(days=100, country_code='DE_LU'):
    """
    Connects to the ENTSO-E API and downloads raw generation data.
    """
    load_dotenv()
    api_key = os.getenv('ENTSOE_API_KEY')

    if not api_key:
        raise ValueError("API key not found. Please check your .env file.")

    client = EntsoePandasClient(api_key=api_key)

    tz = 'Europe/Berlin'
    end = pd.Timestamp.now(tz=tz)
    start = end - pd.Timedelta(days=days)

    print(f"Fetching generation data for {country_code} from {start.strftime('%Y-%m-%d')} to {end.strftime('%Y-%m-%d')}...")

    df = client.query_generation(country_code, start=start, end=end)

    # Keep only actual generation ('Actual Aggregated'), excluding consumption/pumping load
    if isinstance(df.columns, pd.MultiIndex):
        if 'Actual Aggregated' in df.columns.get_level_values(1):
            df = df.xs('Actual Aggregated', level=1, axis=1)
        else:
            df.columns = df.columns.droplevel(1)
    elif len(df.columns) > 0 and isinstance(df.columns[0], tuple):
        agg_cols = [col for col in df.columns if col[1] == 'Actual Aggregated']
        if agg_cols:
            df = df[agg_cols].rename(columns=lambda col: col[0])

    return df