import pandas as pd 

"""
    Refer link :- https://m365.cloud.microsoft/chat/conversation/fdd63e02-c016-49f4-8dee-5e30dd6888fc?fromcode=cmc&redirectid=2175033693D449C28A4D0A476175A431&auth=2&internalredirect=CCM&origindomain=CCM
    
    Pandas Series
    A Series is a 1-dimensional labeled array (like a single column).

    📌 Think of it as:
        One column in Excel
        One attribute in a dataset (salary, age, score)
"""

s = pd.Series([10, 25, 35, 40, 55, 60, 75, 80])
print(s)


"""
    🔹 Pandas DataFrame
    A DataFrame is a 2-dimensional table (rows + columns).

    📌 Think of it as:
        Excel sheet
        SQL table
        API JSON converted to tabular format

    🔹 Key Difference
        Feature	    Series	        DataFrame
        Dimension	1D	            2D
        Represents	Single column	Full table
        Use case	Single metric	Dataset analysis

    📌 Real-world:
    API responses usually arrive as JSON (dict) → perfect for DataFrame creation.

"""

data = {
    "Name": ["Ganesh", "Ajay", "Mani"],
    "Age": [25, 24, 25],
    "Salary": [26000, 70000, 50000]
}
df = pd.DataFrame(data)
print(df)


"""
    Create DataFrame from List
    📌 Real-world:
    Used when reading data from scripts, logs, or manual input.

"""

data = [
    ["Jhon", "QA", 4],
    ["Ganesh", "QA", 2],
    ["Nilson", "Dev", 6],
    ["Telsa", "QA", 4]
]


df = pd.DataFrame(data, columns=["Employee", "Department", "Experience"])
print(df)
print(df.head(2))


"""
    🔹 3. Create DataFrame from CSV

    📌 Real-world:
        Test reports
        Sales data
        Production logs
        Excel exports from tools

    1. df.head() by using this "head()" method we can quickly get limited num of rows like first 3 rows or upto 10 rows
    📌 Used to quickly verify data is loaded correctly.
    
    2. Similarly tail() – Last few rows
    📌 Useful for:
        Checking latest test runs
        Validating appended data
    
    3. info() – Structure of the DataFrame
    Shows:
        Number of rows
        Column names
        Data types
        Null values
    📌 Critical in real projects to detect:
        Missing values
        Wrong data types
        Unexpected columns

    4. describe() – Statistical summary
    Outputs:
        Mean
        Min / Max
        Standard deviation
        Percentiles
    📌 Used in:
        Performance analysis
        Response time analysis
        Sales & revenue reports

    5. 🔹 Index
            Index = row labels (like row numbers in Excel)
       🔹 Columns
            Columns are the features/fields of your dataset.
       🔹 Change Column Names
        📌 Real-world:
        Standardizing column names from messy sources.

    6. 

"""

df = pd.read_csv("stocks.csv")
print(df)
print(df.head(2))
print("\n")
print(df.tail(3))
print("\n")
print(df.info())
print("\n")
print(df.describe())
print("\n")
print(df.index)
print(df.columns)
df.rename(columns={"Ticker": "Ticker_ID"}, inplace=True)
print(df)





