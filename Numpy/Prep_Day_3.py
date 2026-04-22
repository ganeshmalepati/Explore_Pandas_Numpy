"""
    🧱 Stage 1 (Part 3): Indexing, Slicing & Masking in NumPy
    We will cover each concept separately:
        1️⃣ Basic Indexing
        2️⃣ Slicing
        3️⃣ Boolean Indexing (Masking)
        4️⃣ Fancy Indexing

    ✅ 1. Basic Indexing
    🔍 What is Indexing?
        Indexing means accessing a single element from an array using its position.
    👉 NumPy uses zero‑based indexing.


    ✅ Real‑World Use Case
    🔹 ML
        Accessing a specific feature value
        Reading a single training sample

"""

import numpy as np

arr = np.array([10, 20, 30, 40])

print(arr[0])   # First element
print(arr[2])   # Third element
print(arr[-1])  # Last element


matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(matrix[0, 1])  # Row 0, Column 1 → 2
print(matrix[1, 2])  # Row 1, Column 2 → 6
print(matrix[1, 0])


"""
    ✅ 2. Slicing
    🔍 What is Slicing?
    Slicing extracts a subset of data using ranges.

    array[start : stop : step]

    
    ✅ Real‑World Use Case
    🔹 ML
    Splitting dataset:

    X_train = data[:800]
    X_test = data[800:]

    df.iloc[0:100]        # First 100 rows
    df.iloc[:, 1:3]       # Selected columns

"""

arr = np.array([10, 20, 30, 40, 50])

print(arr[1:4])    # [20 30 40]
print(arr[:3])     # [10 20 30]
print(arr[::2])    # [10 30 50]


matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# Extract first two rows and last two columns "2-D Array"
print(matrix[:2, 1:])



"""
    ✅ 3. Boolean Indexing (Masking) ⭐ MOST IMPORTANT
    🔍 What is Boolean Indexing?
        Selecting elements based on conditions.
    👉 Condition returns True / False
    👉 NumPy keeps only True values

    ✅ 4. Fancy Indexing
        🔍 What is Fancy Indexing?
    Selecting multiple specific elements using:
        ✅ Lists
        ✅ Arrays of indices
"""

arr = np.array([10, 25, 30, 5, 40])

mask = arr > 20
print(mask)
print(arr[mask])


arr = np.array([10, 25, 30, 5, 40])

result = arr[(arr > 20) & (arr < 40)]
print(result)



arr = np.array([10, 20, 30, 40, 50])

print(arr[[0, 2, 4]])

matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# Select (0,0), (1,1), (2,2)
print(matrix[[0, 1, 2], [0, 1, 2]])
