# Stock Market Analyzer Dashboard
import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

st.title("📈 Stock Market Analyzer")

ticker = st.text_input(
    "Enter Stock Symbol",
    "AAPL"
)

data = yf.download(
    ticker,
    start="2024-01-01",
    end="2025-01-01"
)

if not data.empty:

    st.subheader("Stock Data")
    st.dataframe(data.tail())

    # Statistics
    highest = data["High"].max().iloc[0]
    lowest = data["Low"].min().iloc[0]
    avg_close = data["Close"].mean().iloc[0]

    col1, col2, col3 = st.columns(3)

    col1.metric("Highest Price", f"${highest:.2f}")
    col2.metric("Lowest Price", f"${lowest:.2f}")
    col3.metric("Average Close", f"${avg_close:.2f}")

    # Moving Averages
    data["MA20"] = data["Close"].rolling(20).mean()
    data["MA50"] = data["Close"].rolling(50).mean()

    st.subheader("Moving Averages")

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(data["Close"], label="Close")
    ax.plot(data["MA20"], label="MA20")
    ax.plot(data["MA50"], label="MA50")

    ax.legend()

    st.pyplot(fig)

    latest_ma20 = data["MA20"].iloc[-1]
    latest_ma50 = data["MA50"].iloc[-1]

    if latest_ma20 > latest_ma50:
        st.success("🟢 Buy Signal")
    else:
        st.error("🔴 Sell Signal")

else:
    st.warning("No data found.")