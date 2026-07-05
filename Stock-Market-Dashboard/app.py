import streamlit as st
import yfinance as yf

st.set_page_config(page_title="Stock Market Dashboard", layout="wide")

st.title("📈Real-Time Stock Market Dashboard")

stock_symbol = st.text_input("Enter Stock Symbol", "AAPL")

if stock_symbol:
    stock = yf.Ticker(stock_symbol)
    data = stock.history(period="5d")

    if not data.empty:
        latest = data.iloc[-1]

        st.subheader(f"{stock_symbol} Stock Information")

        st.write("**Open Price:**", round(latest["Open"], 2))
        st.write("**High Price:**", round(latest["High"], 2))
        st.write("**Low Price:**", round(latest["Low"], 2))
        st.write("**Close Price:**", round(latest["Close"], 2))
        st.write("**Volume:**", int(latest["Volume"]))

        st.subheader("Stock Price Chart")
        st.line_chart(data["Close"])
    else:
        st.error("Invalid stock symbol or no data available.")
