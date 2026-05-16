import pandas as pd

def classify_rtt(rtt):

    if rtt < 0.05:
        return "green"

    elif rtt < 0.1:
        return "orange"

    return "red"

def calculate_rtt(df):
    df["rtt"] = df["time"].diff() # calculates the difference of a DataFrame element compared with another element in the same DataFrame
    df["zone"] = df["rtt"].apply(classify_rtt)
    
    return df
