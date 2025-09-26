import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import requests

# Page setup
st.set_page_config(page_title="Real-Time Stock Sentiment Dashboard", layout="wide")
st.title("📈 Real-Time Stock Sentiment Dashboard")

# Sidebar Inputs
st.sidebar.header("Settings")
stock_symbol = st.sidebar.text_input("Enter Stock Symbol (e.g., RELIANCE.BO)", "RELIANCE.BO")
start_date = st.sidebar.date_input("Start Date", datetime.now() - timedelta(days=30))
end_date = st.sidebar.date_input("End Date", datetime.now())

# Fetch stock data
@st.cache_data
def load_stock_data(symbol, start, end):
    return yf.download(symbol, start=start, end=end)

try:
    data = load_stock_data(stock_symbol, start_date, end_date)

    if not data.empty:
        # Calculate Latest Close with Color
        latest_price = data['Close'][-1]
        prev_price = data['Close'][-2] if len(data) > 1 else latest_price
        price_change = latest_price - prev_price
        percent_change = (price_change / prev_price) * 100 if prev_price != 0 else 0

        color = "green" if price_change > 0 else "red" if price_change < 0 else "black"

        st.markdown(
            f"""
            <h3>Latest Close</h3>
            <p style='font-size:20px; color:black;'>
                ₹{latest_price:.2f}
                <span style='color:{color};'>
                    {price_change:+.2f} ({percent_change:+.2f}%)
                </span>
            </p>
            """,
            unsafe_allow_html=True
        )

        # Plot Stock Price
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(data.index, data['Close'], label="Close Price", color="blue")
        ax.set_title(f"{stock_symbol} Closing Price")
        ax.set_xlabel("Date")
        ax.set_ylabel("Price (₹)")
        ax.legend()
        st.pyplot(fig)

        # Display Raw Data
        st.subheader("Stock Data")
        st.dataframe(data.tail(10))

        # Sentiment Analysis from News API (Example - you can replace with actual)
        st.subheader("Market Sentiment")
        news_url = f"https://newsapi.org/v2/everything?q={stock_symbol}&apiKey=YOUR_API_KEY"
        try:
            response = requests.get(news_url)
            if response.status_code == 200:
                news_data = response.json()
                if "articles" in news_data and news_data["articles"]:
                    for article in news_data["articles"][:5]:
                        st.markdown(f"**{article['title']}**")
                        st.write(article['description'])
                        st.markdown(f"[Read more]({article['url']})")
                else:
                    st.info("No news found for this stock.")
            else:
                st.error("Error fetching news data.")
        except Exception as e:
            st.error(f"News fetch error: {e}")

    else:
        st.warning("No stock data found. Please check the stock symbol or date range.")

except Exception as e:
    st.error(f"Error fetching stock data: {e}")
