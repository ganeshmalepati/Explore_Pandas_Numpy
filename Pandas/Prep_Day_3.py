"""
    Docstring for Prep_Day_3

    ✅ 4. DATA CLEANING & PREPROCESSING (PANDAS)
        Data cleaning is one of the most important steps in Data Analysis & Machine Learning.
        Dirty data → Wrong insights → Poor ML model accuracy.

    Missing data is extremely common in real datasets.
    In Machine Learning → models cannot handle missing values, so cleaning is a mandatory feature‑engineering step.

    🔹 What are missing values?
        Missing values appear as:
        NaN (Not a Number)
        None
        Empty cells in CSVs

    They come from:
        Optional API fields
        Failed test runs
        Incomplete form submissions

    📌 Detect missing values
        df.isna()           – Detect Missing Values
        --> isna() returns True where a value is missing and False elsewhere.
        df.isna().sum()

   🔸 dropna() – Remove Missing Data
        df.dropna()
        df.dropna(axis=0)     drop rows (default)
        df.dropna(axis=1)     drop columns
        df.dropna(how='all')  drop rows only if all values are NaN

    📌 Real-World Use Cases Recap
        ✔ API Payload Cleaning
            Fill missing fields
            Normalize string values
            Validate response schemas
        ✔ Automation Test Results
            Remove duplicate test cases
            Normalize PASS/FAIL statuses
            Convert execution timestamps
        ✔ CSV / Log Exports
            Clean broken rows
            Convert data types
            Filter errors and anomalies

    Refer link:- https://m365.cloud.microsoft/chat/conversation/fdd63e02-c016-49f4-8dee-5e30dd6888fc?fromcode=cmc&redirectid=2175033693D449C28A4D0A476175A431&auth=2&internalredirect=CCM&origindomain=CCM

    Data Selection & Data filtering link name

 
"""

import pandas as pd

data = {
    "test_id": [1, 2, 3, 4],
    "status": ["PASS", "FAIL", None, "PASS"],
    "execution_time": [12.5, 4, 5.8, None]
}

df = pd.DataFrame(data)
print(df.isna())
print(df.isna().sum())
print('\n')
cleaned_data = df.dropna()
print(cleaned_data)



"""
    🧠 When to use dropna

    ✅ What it does
        dropna() removes rows or columns with missing values.

    ✅ Types
        dropna(axis=0) → drop rows
        dropna(axis=1) → drop columns
        dropna(how='any') → remove if any value missing
        dropna(how='all') → remove only if all values missing
        dropna(subset=['Age']) → drop only if Age is missing

    When missing rows are small in number
    When missing values make rows invalid

    ⚠️ Warning
    Dropping blindly may cause data loss
"""

data = {
    "test_id": [1, 2, 3, 4],
    "status": ["PASS", "FAIL", None, "PASS"],
    "execution_time": [12.5, 4, 5.8, 9.4]
}

df = pd.DataFrame(data)
cleaned_data = df.dropna()    # Drop rows with any missing values
print(cleaned_data)



"""
    ✅ 3. fillna() – Fill Missing Values
    ✅ What it does
        fillna() fills missing values using:

        Static value
        Mean, Median, Mode
        Forward fill (ffill) → previous value
        Backward fill (bfill) → next value

        df.fillna(value)
        df.fillna(0)
        df.fillna("UNKNOWN")

"""


data = {
    "test_id": [1, 2, 3, 4],
    "status": ["PASS", "FAIL", None, "PASS"],
    "execution_time": [12.5, 4, 5.8, None]
}

df = pd.DataFrame(data)
df["execution_time"] = df["execution_time"].fillna(df["execution_time"].mean())
cleaned_data = df.fillna(0)
print(df)
print(cleaned_data)



api_data = {
    "user_id": [101, 102, 103],
    "email": ["a@gmail.com", "ganesh@gmail.com", None],
    "is_active": [True, None, False]
}

df = pd.DataFrame(api_data)
df["email"].fillna("no-email@gmail.com", inplace=True)
df["is_active"].fillna(False, inplace=True)


"""
    2️⃣ Removing Duplicate Records
    Why duplicates happen?
    API retries
    Test re-runs
    CSV exports appended multiple times

    df.duplicated()
    df.duplicated().sum()
    df.drop_duplicates()
    df.drop_duplicates(subset=["test_id"])
    df.drop_duplicates(keep="last")


"""

data = {
    "test_id": [1,2,2,3,3,4,5,5],
    "status": ["PASS", "PASS", "PASS", "FAIL", "FAIL", "PASS", "FAIL", "FAIL"]
}

df = pd.DataFrame(data)
new_df = df.drop_duplicates(df)
# test_id = df.drop_duplicates(subset=df['test_id'])
print(new_df)



"""
    3️⃣ Type Conversion (astype)
      Why type conversion is critical
        Data often loads as:
        Numbers → strings
        Dates → objects
        Booleans → strings

    Incorrect types break:
        Calculations
        Filtering
        ML models

    df["execution_date"] = pd.to_datetime(df["execution_date"])

    # Filter recent test runs
    recent_tests = df[df["execution_date"] >= "2026-01-01"]

"""

data = {
    "test_id": [1, 2, 3, 4],
    "status": ["PASS", "FAIL", None, "PASS"],
    "execution_time": [12.5, 4, 5.8, None],
    "status_codes": [200.0, 404, 200.1, 201]

}
df = pd.DataFrame(data)
print(df.dtypes)
df["status_codes"] = df["status_codes"].astype(int)
# df["execution_date"] = pd.to_datetime(df["execution_date"])
print(df.dtypes)
print(df)



"""
    4️⃣ String Operations (str)
        Why string cleaning matters
        Real data has:
            Mixed case
            Extra spaces
            Typos
            Inconsistent values
    
    Convert to lower_case:- df["status"] = df["status"].str.lower()
    Remove spaces:- df["status"] = df["status"].str.strip()
    Replace Values:- df["status"] = df["status"].str.replace("pass", "PASS")
    Check Substring:- df[df["error_message"].str.contains("timeout", case=False)]
    Real World API Error Analysis:- timeouts = df[df["error_message"].str.contains("timeout", na=False)]

    
    ✅ Why needed?
        User names may contain spaces, inconsistent casing
        Product names may contain special characters
        Emails may need splitting
        Useful for feature engineering

        Pandas provides .str functions similar to Python string methods.

    
    ✅ Common String Operations

        Operation           Example
        Lowercase           df["col"].str.lower()
        Remove spaces       df["col"].str.strip()
        Replace text        df["col"].str.replace()
        Extract text        df["col"].str.extract()
        Split text          df["col"].str.split()
        Contains filter     df["col"].str.contains()
"""

data = {
    "test_id": [1, 2, 2, 3, 4],
    "status": [" Pass ", "FAIL", "fail", None, "PASS"],
    "execution_time": ["12.5", None, "11.2", "10", "9.8"],
    "execution_date": ["2026-01-01", "2026/01/02", None, "2026-01-04", "2026-01-05"]
}

df = pd.DataFrame(data)
print(df)
df.drop_duplicates(subset=["test_id"])
df["status"] = df["status"].fillna("NOT_EXECUTED")
df["execution_time"] = df["execution_time"].fillna(0)
df["execution_date"] = df["execution_date"].fillna(0)
print(df)
df["status"] = (df["status"].str.strip().str.upper())
df.drop_duplicates(subset=["test_id"])
print(df)


df = pd.DataFrame({
    "Name": ["  Amit ", "RIYA", "samuel"],
    "Email": ["amit@gmail.com", "riya@yahoo.com", "sam@company.com"]
})

# Remove spaces
df["Name"] = df["Name"].str.strip()

# Convert to lowercase
df["Name"] = df["Name"].str.lower()

# Extract domain from email
df["Domain"] = df["Email"].str.split("@").str[1]

# Check if email is Gmail
df["is_gmail"] = df["Email"].str.contains("gmail")
print(df)