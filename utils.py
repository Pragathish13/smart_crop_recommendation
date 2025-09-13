import pandas as pd
from datetime import datetime

def recommend_fertilizer(n, p, k, ph):
    if n < 30:
        return "Apply Urea (for Nitrogen)"
    elif p < 30:
        return "Apply SSP (for Phosphorus)"
    elif k < 30:
        return "Apply MOP (for Potassium)"
    elif ph < 5.5:
        return "Apply Lime (Increase pH)"
    elif ph > 7.5:
        return "Apply Sulphur (Reduce pH)"
    else:
        return "No major fertilizer needed"

def get_current_season():
    month = datetime.now().month
    if 6 <= month <= 10:
        return "Kharif"
    elif 11 <= month <= 3 or month == 1:
        return "Rabi"
    elif 3 < month < 6:
        return "Zaid"
    return "Annual"

def get_crop_profit_data(crop_name):
    df = pd.read_csv("crop_economics.csv")
    row = df[df["Crop"].str.lower() == crop_name.lower()].iloc[0]

    income = row["Yield_per_acre_kg"] * row["Market_price_per_kg"]
    profit = income - row["Cost_per_acre"]

    return {
        "crop": row["Crop"],
        "season": row["Season"],
        "cost": row["Cost_per_acre"],
        "market_price": row["Market_price_per_kg"],
        "yield": row["Yield_per_acre_kg"],
        "income": income,
        "profit": profit,
        "profit_status": "Profit" if profit > 0 else "Loss",
        "season_valid": row["Season"] == get_current_season()
    }
