"""
    ✅ 6. GROUPBY, AGGREGATIONS & PIVOT TABLES — COMPLETE GUIDE


    ✅ Summary Table (Quick Revision)
    Concept         Description             Best Use
    groupby()       Split + aggregate       Category → Summary
    Aggregations    sum, mean, count        Numeric summaries
    pivot_table     Rows × Columns summary  Excel-like pivot
    

    ✅ 1. GROUPBY (groupby())
    ✅ What is groupby?
        groupby() is used to split → apply → combine:

    Split the data into groups
    Apply a function (mean, sum, count, etc.)
    Combine the results into a new DataFrame

    It's equivalent to SQL

    SELECT column, AVG(value)
    FROM table
    GROUP BY column;

"""

import pandas as pd

data = {
    "test_id": [1, 2, 3, 4, 5, 6],
    "status": ["PASS", "FAIL", "PASS", "PASS", "FAIL", "PASS"],
    "execution_time": [12.5, 4, 5.8, 4.6, 3.5, 6]
}

df = pd.DataFrame(data)
avg_exe_time = df.groupby("status")["execution_time"].mean()
print(avg_exe_time)


avg_test_id = df.groupby("status").mean()
print(avg_test_id)


df_csv_data = pd.read_csv('stocks.csv')
avg_vol = df_csv_data.groupby('Sector')['Volume'].mean()
avg_price = df_csv_data.groupby('Sector')['Price'].mean()
print(f"Avg_Price from the different Sectors: {avg_price}")
print(f"Avg_Volume from the different Sectors: {avg_vol}")

max_val_vol = df_csv_data.groupby("Sector")["Volume"].max()
print(max_val_vol)
max_val_price =df_csv_data.groupby("Sector")["Price"].max()
print(max_val_price)

final_result = df_csv_data.groupby("Sector").agg({
    "Volume": ["mean", "max", "sum"],
    "Price": ["mean", "max", "count", "sum"]
})
print(f"The final result of the stocks: {final_result}")


df = pd.DataFrame({
    "City": ["Delhi", "Delhi", "Mumbai", "Mumbai", "Chennai"],
    "Sales": [200, 300, 400, 350, 280],
    "Quantity": [3, 5, 6, 4, 2]
})

# Average sales per city
avg_sales = df.groupby("City")["Sales"].mean()
print(avg_sales)

# Multiple columns
avg_all = df.groupby("City").mean()
print(avg_all)

final_result_sales = df.groupby("City").agg({
    "Sales": ["mean", "max", "count"],
    "Quantity": ["sum", "count"]
})
print(f"The final result of the Sales:{final_result_sales}")



"""
    ✅ 2. AGGREGATIONS (sum, mean, count, etc.)
        Aggregations summarize data.
    You can apply them to:
        ✅ Entire DataFrame
        ✅ Specific columns
        ✅ After groupby
        ✅ With multiple functions (agg)

    
"""

vol_sum = df_csv_data["Volume"].sum()
print(vol_sum)
price_sum = df_csv_data["Price"].sum()
print(price_sum)
price_count = df_csv_data["Sector"].count()
print(f"The count of each sector price is: {price_count}")





"""
    ✅ 3. PIVOT TABLES (pivot_table)
    ✅ What is a pivot table?
        A pivot table summarizes data using:
        ✅ Rows
        ✅ Columns
        ✅ Aggregations
    It is similar to Excel pivot tables.
        Better than groupby when:
        ✅ Multiple grouping levels
        ✅ Both rows & columns needed
        ✅ Need totals and subtotals
        ✅ Multi-variable summary
"""

df = pd.DataFrame({
    "City": ["Delhi", "Delhi", "Mumbai", "Mumbai", "Chennai"],
    "Month": ["Jan", "Feb", "Jan", "Feb", "Jan"],
    "Sales": [200, 300, 400, 350, 280]
})

pivot = pd.pivot_table(
    df,
    values="Sales",
    index="City",
    columns="Month",
    aggfunc="sum",
)

