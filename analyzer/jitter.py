def calculate_jitter(df):

    df["jitter"] = (
        df["rtt"].diff().abs()
    )

    return df