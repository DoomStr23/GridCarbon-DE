import pandas as pd


def _get_series(df, column_name):
    """Safely retrieves a column as a zero-filled Series if present, else zeros."""
    if column_name in df.columns:
        return df[column_name].fillna(0)
    return pd.Series(0.0, index=df.index)


def clean_generation_data(df):
    """
    Groups raw ENTSO-E technologies into broader categories and averages into hourly data.
    """
    print("Cleaning and grouping the data...")
    df = df.dropna(how='all')
    grouped_df = pd.DataFrame(index=df.index)

    grouped_df['Wind'] = _get_series(df, 'Wind Offshore') + _get_series(df, 'Wind Onshore')
    grouped_df['Solar'] = _get_series(df, 'Solar')
    grouped_df['Coal'] = (
        _get_series(df, 'Fossil Brown coal/Lignite') + _get_series(df, 'Fossil Hard coal')
    )
    grouped_df['Gas'] = (
        _get_series(df, 'Fossil Gas') + _get_series(df, 'Fossil Coal-derived gas')
    )

    total_generation = df.fillna(0).sum(axis=1)
    known_generation = grouped_df[['Wind', 'Solar', 'Coal', 'Gas']].sum(axis=1)
    grouped_df['Other'] = (total_generation - known_generation).clip(lower=0)

    hourly_df = grouped_df.resample('h').mean()
    return hourly_df


def calculate_co2_intensity(df):
    """
    Calculates the hourly carbon intensity of the grid (gCO2eq/kWh).
    """
    print("Calculating carbon intensity...")
    result = df.copy()

    # Approximate life-cycle emission factors (gCO2eq/kWh)
    factors = {
        'Coal': 820,
        'Gas': 490,
        'Other': 100,
        'Wind': 11,
        'Solar': 48,
    }

    total_emissions = sum(result[tech] * factor for tech, factor in factors.items())
    total_generation = result[list(factors.keys())].sum(axis=1)

    result['CO2_Intensity_g_kWh'] = total_emissions / total_generation.replace(0, pd.NA)

    return result