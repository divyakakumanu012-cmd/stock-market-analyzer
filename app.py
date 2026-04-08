import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

st.title("📈 Stock Market Analyzer")

stock = st.text_input("Enter Stock Symbol (e.g., AAPL)", "AAPL")

if st.button("Analyze"):
    data = yf.download(stock, start="2023-01-01", end="2024-01-01")

    data['MA50'] = data['Close'].rolling(window=50).mean()
    data['MA200'] = data['Close'].rolling(window=200).mean()

    st.write("### Stock Data", data.tail())

    fig, ax = plt.subplots()
    ax.plot(data['Close'], label='Close Price')
    ax.plot(data['MA50'], label='50-Day MA')
    ax.plot(data['MA200'], label='200-Day MA')

    ax.set_title(f"{stock} Stock Analysis")
    ax.legend()

    st.pyplot(fig)