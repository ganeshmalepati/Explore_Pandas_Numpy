"""
    Day 4

    ✅ Why Merging/Joining/Concatenating Are Important?
    These operations help you combine datasets, which is essential for:
        ✅ Feature engineering
        ✅ Data cleaning
        ✅ Multi-source data integration
        ✅ Creating training datasets
        ✅ BI dashboards & analytics

    Example:
        Customer data + Transaction data
        Orders + Delivery + Product details
        Student data + Exam marks + Attendance
    
    
    ✅ 1. MERGING (merge())
    ✅ What is merging?
        Merging is used to combine two DataFrames based on common columns.
        It works like SQL joins:
            inner
            left
            right
            outer

            
        ✅ When to use merge()?
        ✅ When both tables share a common column
        ✅ When doing SQL‑like joins
        ✅ When performing feature engineering from multiple sources
    
    
"""


import pandas as pd

data_1 = {
    "cust_id": [1, 2, 3, 5],
    "Name": ["Ganesh", "Anjali", "Jhon", "Geetha"]
}

df_customers = pd.DataFrame(data_1)

data_2 = {
    "cust_id": [1, 2, 3, 4],
    "Order_Amount": [500, 750, 850, 1000]
}

df_orders = pd.DataFrame(data_2)

inner = pd.merge(df_customers, df_orders, on="cust_id", how="inner")    # Inner Join (common values only)
print(inner)

print('\n')

left = pd.merge(df_customers, df_orders, on="cust_id", how="left")      # Left Join (all customers, match if possible)
print(left)

print('\n')

right = pd.merge(df_customers, df_orders, on="cust_id", how="right")     # Right Join
print(right)

print('\n')

outer = pd.merge(df_customers, df_orders, on="cust_id", how="outer")    # Outer Join (all records)
print(outer)





"""
    ✅ 2. JOINING (join())
    ✅ What is joining?
        join() is similar to merge but works using index instead of columns.
    It is used for:
        ✅ Joining DataFrames with the same index
        ✅ Simpler syntax than merge()

        
    ✅ When to use join()?
        When both DataFrames are indexed by the same key (e.g., employee names, IDs)
        When you want a cleaner syntax than merge
        When working with time-series (joining by date index)
    
    
"""

df1 = pd.DataFrame({
    "Age": [28, 24, 30]
}, index=["Amit", "Riya", "Sam"])

df2 = pd.DataFrame({
    "Salary": [50000, 60000, 55000]
}, index=["Amit", "Riya", "Sam"])

# Join on index
result = df1.join(df2)
print(result)
print('\n')



"""
    ✅ 3. CONCATENATING (concat())
    ✅ What is concatenation?
        Concatenation means stacking DataFrames:
    ✅ Row-wise → Add more rows
    ✅ Column-wise → Add more columns

    Think of it like:
        Append one dataset below another
        Append new columns from another dataset

    ✅ When to use concat()?
    ✅ Combine datasets of same structure
    ✅ Append data from multiple files
    ✅ Append monthly/weekly logs
    ✅ Create wide datasets by adding new columns


"""


df_1 = pd.DataFrame({"Name": ["Ganesh", "Malepati"]})
df_2 = pd.DataFrame({"Name": ["Kullayamma", "Ramana"]})
final_df_row = pd.concat([df_1, df_2], axis=0)
print(final_df_row)

df_3 = pd.DataFrame({"Age": [25, 27]})
df_4 = pd.DataFrame({"Salary": [26000, 50000]})
final_df_col = pd.concat([df_3, df_4], axis=1)
print(final_df_col)

print(pd.concat([df_1, df_2], axis=0))
print(pd.concat([df_3, df_4], axis=1))


"""
    ✅ Summary Table (Easy Revision)

    Operation       Works On            Use Case
    merge()         Common column       SQL-style joins
    join()          Index               Time-series, simple joins
    concat()        Entire DataFrame    Append rows/columns


    ✅ ML Relevance
    Merging & concatenating are critical steps in ML pipelines:
    ✅ Feature Engineering

    Combine dataset A (demographics) + dataset B (transactions) + dataset C (credit score)

    ✅ Preparing training data

    Merge features + labels
    Merge train/test sets after transformation

    ✅ Time‑series forecasting

    Joining datasets based on date indices

    ✅ Handling multi-table databases

    Kaggle datasets
    Retail & banking datasets
    CRM + product + sales datasets
"""