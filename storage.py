import pandas as pd
import os

FILE = "expenses.csv"

def save_expense(amount, category):
    df = pd.DataFrame([[amount, category]], columns=["Amount", "Category"])

    if not os.path.exists(FILE):
        df.to_csv(FILE, index=False)
    else:
        df.to_csv(FILE, mode='a', header=False, index=False)

def load_data():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)
    return pd.DataFrame(columns=["Amount", "Category"])