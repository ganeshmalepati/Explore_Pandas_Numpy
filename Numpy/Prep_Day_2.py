"""
    🧱 Stage 1 (Part 2) — NumPy Array Creation Techniques
    NumPy provides many efficient functions to create arrays without manually typing values. These are extremely important in machine learning, data preprocessing, mathematical simulations, and Pandas integrations.
    We will cover:
        ✅ arange
        ✅ linspace
        ✅ zeros
        ✅ ones
        ✅ eye
        ✅ full
        ✅ random.rand
        ✅ random.randn
"""

"""
    ✅ 1. np.arange()
    ✅ What it does
        Creates an array with values in a range (like Python’s range), but returns a NumPy array.

    np.arange(start, stop, step)

    ✅ Real‑World Use Cases
    🔹 Machine Learning
        Creating sequences for indexing and batching
        Generating time steps for time‑series data
"""


import numpy as np
import pandas as pd

data = np.arange(1, 90, 4)
print(f"The array data is : {data}")


pd_data = pd.DataFrame({
    "Value": [10, 20, 40]
}, index=np.arange(1, 4))

print(pd_data)



"""
    ✅ 2. np.linspace()
    ✅ What it does
        Creates an array of evenly spaced values between two numbers.
    
    np.linspace(start, stop, num)
"""

d1 = np.linspace(0, 1, 3)
print(d1)


"""
    ✅ 3. np.zeros()
    ✅ What it does
        Creates an array filled with 0s.
    np.zeros(shape)

    
    ✅ 4. np.ones()
    ✅ What it does
    Creates an array filled with 1s.

    np.ones(shape)

"""


zeros_arr = np.zeros((3, 3))
print(zeros_arr)

d2 = np.zeros((10, 20))
print(d2)


ones_arr = np.ones((2, 4))
print(ones_arr)


"""
    ✅ 5. np.eye()
    ✅ What it does
    Creates an identity matrix.

    np.eye(N)


"""

identity = np.eye(4)
print(identity)


"""
    ✅ 6. np.full()
    ✅ What it does
    Creates an array filled with a specified constant value.

    np.full(shape, fill_value)
"""

d3 = np.full((3, 9), 11)
print(d3)


"""
    ✅ 7. np.random.rand()
    ✅ What it does
    Generates uniform random numbers BETWEEN 0 and 1.

    np.random.rand(shape)

    ✅ Real‑World Use Cases
    🔹 Machine Learning
        Weight initialization
        Sampling test data
        Synthetic datasets
"""

rand_d4 = np.random.rand(11, 15)
print(rand_d4)



"""
    ✅ 8. np.random.randn()
    ✅ What it does
    Generates numbers from a normal distribution (mean = 0, std = 1).

    np.random.randn(shape)
"""

normal_dist_arr = np.random.randn(3, 3)
print(normal_dist_arr)


"""

✅ Summary Table (Simple & Clean)

    Function                Purpose                     Common Use Cases
    arange                  Sequence with step          ML batching, timestamps
    linspace                Even spacing                Plotting, continuous ranges 
    zeros                   All zero values             Bias initialization
    ones                    All ones                    Adding constant bias
    eye                     Identity matrix             Linear algebra (ML)
    full                    Filled with custom number   Padding/masking
    rand                    Uniform random              Weight initialization
    randn                   Normal distribution         Statistical data

"""