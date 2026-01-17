import pandas as pd
import streamlit as st
import datetime
import yfinance as yf

col1, col2 = st.columns(2)

with col1:
    start_date = st.date_input("Choose Start Date", datetime.date(2019, 1, 1))

with col2:
    end_date = st.date_input("End Date", datetime.date(2022, 12, 31))


ticker_symbol = st.text_input("Enter a Stock Sumbol", "AAPL", key="placeholder")
ticker_data = yf.Ticker(ticker_symbol)

ticker_df = ticker_data.history(start = f"{start_date}", end=f"{end_date}")

st.write(f'''
    ## {ticker_symbol}'s EOD Price      
''')

st.dataframe(ticker_df)

st.write("## Daily Closing Price Chart")

st.line_chart(ticker_df["Close"])

st.write("## Volumes of Shares Traded on Each Day")

st.line_chart(ticker_df["Volume"])