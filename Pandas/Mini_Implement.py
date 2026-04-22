import pandas as pd
import matplotlib.pyplot as mp
import seaborn as sb

df = pd.read_csv('stock_data.csv')
df['Invested_Value'] = df["Buy_Price"] * df["Quantity"]
df["Current_Value"] = df["Current_Price"] * df["Quantity"]
df["Profit_Loss"] = df["Current_Value"] - df["Invested_Value"]
df["Return_%"] = (df["Profit_Loss"] / df["Invested_Value"]) * 100

total_investment = df["Invested_Value"].sum()
total_current = df["Current_Value"].sum()
overall_p_l = df["Profit_Loss"].sum()
overall_return  = (overall_p_l / total_investment) * 100


mp.figure(figsize=(12, 10))
mp.bar(df["Stock"], df["Current_Value"])
mp.title("My Investments")
mp.show()
