import numpy as np
import pandas as pd
import streamlit as st
import math


## title + description
st.title("Stock Correlation App")
st.markdown("""
Upload an Exel file of daily closing prices (Rows: DATES; Columns: Stocks).
""")

## file uploader
uploaded = st.file_uploader(
    "Upload your Stock Prices file",
    type=["xls", "xlsx"],
    help="Excel must have Stock tickers as rows and dates as columns :: Dates row/column should be titled 'DATES' (all capital)"
)

if uploaded is not None:

    df_up = pd.read_excel(uploaded, header=1)
    df_up.set_index("DATES", inplace=True)
    df = df_up.T
    pd.to_datetime(df.index, errors='raise', dayfirst=True)

    returns = df.pct_change().dropna()
    correlation = returns.corr()

    st.subheader("Returns - Standardized Prices")
    st.dataframe(returns, height = 300)

    ticker = st.selectbox("Pick a Stock", options=returns.columns.tolist())
    s = correlation[ticker].drop(ticker)
    top20 = s.nlargest(20).reset_index().rename(columns={"index":"Stocks", ticker:"Corelation"})
    bot20 = s.nsmallest(20).reset_index().rename(columns={"index":"Stocks", ticker:"Correlation"})

    col1, col2 = st.columns(2)
    with col1:
        st.subheader(f"The Top 20 Correlated Stocks with {ticker} are:")
        st.table(top20)
    with col2:
        st.subheader(f"The Bottom 20 Correlated Stocks with {ticker} are:")
        st.table(bot20)
        
    
    
