import warnings

import pandas as pd


def load_data():

    try:

        df = pd.read_csv("data/warranty_data.csv").copy()

        with warnings.catch_warnings():
            warnings.filterwarnings(
                "ignore",
                message=".*ChainedAssignmentError.*",
                category=FutureWarning,
            )

            df["complaint date"] = pd.to_datetime(
                df["complaint date"],
                errors="coerce"
            )
            df["Year"] = df["complaint date"].dt.year
            df["Month"] = df["complaint date"].dt.month_name()
            df["Quarter"] = df["complaint date"].dt.quarter

        return df

    except Exception as e:
        print("Data Loading Error:", e)
        return pd.DataFrame()