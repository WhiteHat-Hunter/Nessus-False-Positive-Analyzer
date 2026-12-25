import pandas as pd


def load_report(path):

    if path.endswith(".csv"):

        return pd.read_csv(
            path,
            low_memory=False
        )

    elif path.endswith(".xlsx"):

        return pd.read_excel(
            path
        )

    raise Exception(
        "Unsupported file type"
    )