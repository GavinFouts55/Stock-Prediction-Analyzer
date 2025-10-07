import streamlit as st
import yfinance as yf
import pandas as pd
from datetime import date

# Header
st.title("📈 Stock Prediction Analyzer")
st.write("Team 20 Prototype by Gavin Fouts, Jeff Hummel and Adriane Guzman")

# Sidebar
st.sidebar.header("Stock Input")
ticker = st.sidebar.text_input("Enter Stock Ticker (e.g: AAPL, TSLA, MSFT)", "AAPL")
start_date = st.sidebar.date_input("Start Date", date(2024, 1, 1))
end_date = st.sidebar.date_input("End Date", date.today())

# Stock Data Section
st.subheader(f"Historical data for {ticker}")

try:
    # This downloads the stock data from yahoo finance and inputs it into data and line charts
    data = yf.download(ticker, start=start_date, end=end_date)
    if not data.empty:
        st.dataframe(data.tail())
        st.line_chart(data['Close'])
    else:
        # If ticker is incorrect/nonexistent, error msg
        st.warning("No data found for the given ticker or data range")
except Exception as e:
    st.error(f"Error fetching data: {e}")
    
# Mock News and Sentiment Section

st.subheader("Recent News and Sentiment Analysis")
sample_news = [
    {"title": f"{ticker} reports quarterly earnings beat expectations", "sentiment": "Positive"},
    {"title": f"{ticker} faces potentional supply chain delays", "sentiment": "Negative"},
]
for item in sample_news:
    st.write(f"***{item['title']}** - Sentiment: {item['sentiment']}")

# Mock Model Prediction Section
st.subheader("Model Prediction")
st.caption("(Mock Data for what the AI models will show)")
column1, column2 = st.columns(2)

with column1:
    # Column that shows what you should do based off predictions
    st.metric(label = "Predicted Action", value = "Buy", delta = "+2.3% expected gain")
    # Column that gives you the predicted price for tomorrow
with column2:
    st.metric(label= "Predicted Price (Tomorrow)", value = "$192.45")
    
# Footer
st.write("---")
st.caption("This is the prototype UI for the Intelligent Stock Market Predictor")
