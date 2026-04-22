"""
    ✅ 7. DATA VISUALIZATION (PANDAS + MATPLOTLIB + SEABORN)
        Data visualization is essential for:
            Exploratory Data Analysis (EDA)
            Finding trends & patterns
            Outlier detection
            Feature understanding in ML
            Business storytelling
    
    ✅ 1. PANDAS BUILT-IN PLOTTING
        (Pandas uses Matplotlib internally)
        ✅ What is it?
            Pandas DataFrames and Series have a .plot() method that makes quick visualizations easy.
        ✅ Why use it?
            ✅ Fast
            ✅ Easy
            ✅ Great for simple EDA
            ✅ Works directly on DataFrames

    ✅ 2. MATPLOTLIB
        (Most powerful, low‑level plotting library)
    ✅ What is Matplotlib?
        Matplotlib is the foundation of most Python visualization libraries.
    ✅ Customizable
    ✅ Good for dashboards
    ✅ Supports hundreds of chart types


    ✅ Common Charts in Matplotlib
        Line chart
        Bar chart
        Scatter plot
        Pie chart
        Histogram
        Subplots

    
"""


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as mp

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "Jun", "Jul"],
    "Expenditure": [7500, 5750, 6500, 6600, 7000, 8000],
}

df = pd.DataFrame(data)

df.plot(x="Month", y="Expenditure", kind="line")
mp.show()


df.plot(x="Month", y="Expenditure", kind="bar")
mp.show()

df.plot(x="Month", y="Expenditure", kind="pie")
mp.show()



months = ["Jan", "Feb", "Mar", "Apr", "Jun", "Jul"]
sales = [7500, 5750, 6500, 6600, 7000, 8000]


mp.figure(figsize=(6, 4))
mp.plot(months, sales, marker='o', color="red")
mp.title("Expenditure Data")
mp.xlabel("Month")
mp.ylabel("Expenditure")
mp.grid(True)
mp.show()




"""
    ✅ 3. SEABORN
        (Built on top of Matplotlib, best for statistical plots)
    ✅ What is Seaborn?
        Seaborn makes beautiful and statistical plots easily.
    ✅ Excellent styling
    ✅ Great for correlation & distribution analysis
    ✅ Perfect for EDA & ML preprocessing


    ✅ Popular Seaborn Functions
    Function            Chart-Type
    sns.histplot()      Histogram
    sns.boxplot()       Boxplot
    sns.barplot()       Bar Chart
    sns.scatterplot()   Scatter
    sns.heatmap()       Correlation heatmap


    ✅ Summary Table (Easy Revision)
    Library             Strength                    When to Use
    Pandas Plotting     Simple, fast                Quick EDA
    Matplotlib          Highly customizable         Detailed reports & dashboards
    Seaborn             Beautiful statistical plots ML/EDA & correlation analysis


"""

df = sns.load_dataset('tips')
sns.histplot(df["total_bill"], kde=True)
mp.show()


# Correlation heatmap
# sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
# mp.show()

