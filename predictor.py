import pandas as pd

def predict_next_month(df):
    if df.empty or len(df) < 2:
        return "Not enough data to predict."

    total = df["Amount"].sum()
    avg = total / len(df)

    predicted = avg * 30

    return f"📊 Estimated next month spending: ₹{round(predicted, 2)}"