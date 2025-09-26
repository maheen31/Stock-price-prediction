# Stock-price-prediction
The Real-Time Stock Sentiment Dashboard is a Python-based web application built with Streamlit that combines live stock price tracking with market sentiment analysis — all without relying on paid APIs.

🚀 Features

Live Stock Data – Fetches real-time stock prices and intraday trends using yfinance.

Price Insights – Displays latest close price, percentage change, and visually indicates gains/losses with color-coded metrics.

News Scraping – Collects recent financial news headlines related to the selected company using web scraping.

Sentiment Analysis – Applies NLP with TextBlob (or VADER) to analyze news headlines and classify them as positive, negative, or neutral.

Interactive Visualizations – Uses Streamlit and Matplotlib to render stock price charts and sentiment insights in a clean dashboard UI.

Customizable Inputs – Users can select stock tickers (e.g., RELIANCE.NS, MRF.NS, AAPL, TSLA), set time intervals, and adjust headline limits.

🛠️ Tech Stack

Python

Streamlit – Web application framework

yfinance – Stock market data

BeautifulSoup / Requests – Web scraping for news headlines

TextBlob / VADER – Sentiment analysis

Matplotlib / Altair – Data visualization

📊 Use Case
This project bridges quantitative stock price movements with qualitative news sentiment, giving traders, investors, and researchers a quick snapshot of how the market feels about a company in real time.
