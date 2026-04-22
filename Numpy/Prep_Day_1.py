"""
    Refer Link:- https://m365.cloud.microsoft/chat/conversation/5d3c365b-44c1-4e1a-8f8e-5a12d1051a20?fromcode=cmc&redirectid=2175033693D449C28A4D0A476175A431&auth=2&internalredirect=CCM&origindomain=CCM
    
    NumPy (Numerical Python) is the foundational library for mathematical, statistical, and array-based operations. Every ML/AI framework internally uses similar concepts (PyTorch uses Tensor, TensorFlow uses EagerTensor, etc.).
    Below are the three fundamental concepts:
        ✅ ndarray structure
        ✅ Shapes and dimensions (shape, ndim, size)
        ✅ Data types (dtype, astype)

        
    ✅ 1. Understanding the NumPy ndarray
    🔍 What is an ndarray?
        An ndarray (n-dimensional array) is the main data structure of NumPy.

    You can think of it like:
        0‑D: a number
        1‑D: a list
        2‑D: a matrix
        3‑D: an image (height × width × channels)
        N‑D: higher‑dimensional scientific data

    Unlike Python lists, NumPy arrays:
        ✅ Store elements of the same data type
        ✅ Are stored in a contiguous block in memory
        ✅ Perform operations much faster

        
    ✅ Real‑World Use Cases
    🔹 Machine Learning

        Training data stored as 2D arrays → rows = samples, columns = features
        Weight matrices and activation outputs are stored as ndarrays

    🔹 Image Processing

        Images represented as 3D arrays (height × width × channels)

    🔹 Pandas Integration
        Pandas internally uses NumPy arrays for:

    Efficient column storage
    Fast vectorized operations (df["col"] * 2)
    Handling missing data (np.nan)
    
"""

import numpy as np

scaler = np.array(5)
one_dim = np.array([23, 3, 56, 67, 45, 56])
two_dim = np.array([[23, 54, 65, 76, 87], [234, 664, 767, 786, 979]])
tensor = np.array([[[1, 2], [3, 4]]])
one_dim_float = np.array([345.56, 56.66, 67.789, 12.345, 464.67])
print(f"This is a scaler data: {scaler}")
print(f"This is one dimension data: {one_dim}")
print(f"This is a two-dimesion data: {two_dim}")
print(f"This is a three-dimesion data: {tensor}")
print(f"The data type of the given data: {one_dim_float.dtype}")




"""
    ✅ 2. Shapes, Dimensions, and Size
    Understanding array dimensions is critical in ML — many model errors come from wrong shapes.

    🔢 (a) shape
    Tells the structure of the array → number of elements in each dimension.

    🔢 (b) ndim
    Gives the number of dimensions.

    🔢 (c) size
    Counts total elements.

    
    ✅ Real‑World Use Cases
    🔹 ML Model Input Shapes

        A neural network expects fixed input size: e.g.

    Image: (224, 224, 3)
        MNIST digits: (28, 28, 1)

    🔹 Data Cleaning (Pandas)

    Checking shape of DataFrame → df.shape
    Ensuring equal number of values across columns
"""


data = np.array([[23, 54, 65, 76, 87], [234, 664, 767, 786, 979]])

print(f"The shape of the given array: {data.shape}")
print(f"The size of the given array: {data.size}")
print(f"The dimesion of the given array: {data.ndim}")
print(data.dtype)


# reshape 1D data into 2D matrix for ML model
arr = np.array([1,2,3,4]).reshape(2,2)
print(arr)


"""
    ✅ 3. Data Types (dtype, astype)
    Every array has a single data type for fast computation.

    🔍 Common NumPy dtypes
    dtype               Description
    int32 / int64       integers
    float32 / float64   floating points (common in ML)
    bool                boolean values
    str or object       strings (slow, avoid in ML)

    ✅ Real‑World Use Cases
    🔹 ML Model Precision

    Deep learning uses float32 for GPU speeds
    Scientific computing uses float64 for high precision


"""

