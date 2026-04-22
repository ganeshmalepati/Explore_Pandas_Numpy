import streamlit as st
import pandas as pd
import numpy as np


st.title("Hello Ganesh Malepati!")

st.write("This is a Ganesh Malepati Portfolio")


df = pd.DataFrame(
    {
        'first': [1,2,3,4,5,6],
        'second': [20,30,40,50,60,70]
    }
)

st.write("Show me the dataframe")
st.write(df)

chartdata = pd.DataFrame(np.random.randn(20, 3), columns=['a', 'b', 'c'])
st.line_chart(chartdata)