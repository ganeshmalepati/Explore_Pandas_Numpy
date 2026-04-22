"""
    Docstring for Prep_Day_2
    Pandas Day 2 – Data Selection & Filtering (Deep Dive)
    df["coloum"]
    📌 Real-world use case:
    Extract only response time column from API logs.

    Select multiple columns
    df[["coloum_1", "coloum_2"]]
    📌 Real-world use case:
        Extract test_name and status from test execution results.

    🔹 Dot notation (use carefully)
    "df.salary"
"""




import pandas as pd

data = {
    "emp_id": [101, 102, 103, 104, 105],
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "department": ["QA", "Dev", "QA", "Dev", "QA"],
    "salary": [50000, 60000, 55000, 70000, None],
    "experience": [3, 5, 4, 6, 2]
}

df = pd.DataFrame(data)
print(df)
print(df['name'])
print(df[["emp_id", "salary"]])
print(df.experience)



"""
    2️⃣ Row Selection Using loc[] (Label-based)
    🔹 What is loc[]?
        Label-based selection
        Works with index labels
        Supports conditions
    
    Pandas offers two powerful tools:
        ✅ (A) .loc → Label-based
        Works based on row labels (index names).
        ✅ (B) .iloc → Integer-based
        Works based on index numbers (0,1,2...)
    
"""


data = {
    "emp_id": [101, 102, 103, 104, 105],
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "department": ["QA", "Dev", "QA", "Dev", "QA"],
    "salary": [50000, 60000, 55000, 70000, None],
    "experience": [3, 5, 4, 6, 2]
}

single_row = df.loc[0]
iloc_values = df.iloc[1]
print(iloc_values)
print(single_row)
multi_row_and_col = df.iloc[0:4, 1:4]
print(multi_row_and_col)
multi_rows = df.loc[1:4]
print(multi_rows)


"""
    🔹 Select rows & columns together
    📌 Real-world use case:
    Select specific test cases & their execution status.

    ✅ Real‑World Use Cases
    Method              Use Case✅ 
    ✅ loc             When index = Customer IDs, Employee IDs 
    ✅ iloc            Fetch top 5 selling products (iloc[0:5])
    ✅ loc             Get rows between specific dates in time-series
    ✅ iloc            Machine learning: Select first 80% rows for training

    
    🔹 Difference Between loc and iloc
        Feature	    loc	            iloc
        Selection	Label-based	    Position-based
        End index	Included	    Excluded
        Conditions	Yes	️
"""


data = {
    "emp_id": [101, 102, 103, 104, 105],
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "department": ["QA", "Dev", "QA", "Dev", "QA"],
    "salary": [50000, 60000, 55000, 70000, None],
    "experience": [3, 5, 4, 6, 2]
}
rows_and_col_1 = df.loc[2:4, ["department", "experience"]]
# For the above case only department and exerience will fetch 
print(rows_and_col_1)
rows_and_col = df.loc[2:4]
# In this case the entire row with all colums can be fetched and printed in the output
print(rows_and_col)


"""
    ✅ 3. BOOLEAN FILTERING
        Boolean filtering means selecting rows based on True/False conditions.


    ✅ Real‑World Use Cases
    Industry                Use Case
    ✅ Banking              Customers with credit score < 700
    ✅ E‑commerce           Orders with price > ₹10,000
    ✅ HR                   Employees with Age > 30
    ✅ Healthcare           Patients with BloodPressure > 140

            
        🧪 Test Execution Logs

        failed_tests = df[
            (df['status'] == 'FAILED') & 
            (df['execution_time'] > 5)
        ]


        🌐 API Response Analysis

        slow_apis = df[df['response_time'] > 2000]



        🐞 Bug Report Filtering

        critical_bugs = df[
            (df['severity'] == 'Critical') & 
            (df['status'] == 'Open')
        ]

    
"""


data = {
    "emp_id": [101, 102, 103, 104, 105],
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "department": ["QA", "Dev", "QA", "Dev", "QA"],
    "salary": [50000, 60000, 55000, 70000, None],
    "experience": [3, 5, 4, 6, 2]
}

df = pd.DataFrame(data)
print(df)
print(df["department"] == 'QA')
print(df["name"] == "David")
print(df["salary"] >= 60000)



"""
    ✅ 4. MULTI‑CONDITION QUERIES
    Combine conditions using:
    perator             Meaning
    &                   AND
    `                   `
    ~                   NOT


"""

print((df["experience"] > 3) & (df['salary'] >= 50000))