# Import libraries
import yfinance as yf
import pandas as pd
import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt
from io import StringIO

# Function to get revenue data
def get_revenue_data(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    html_data = requests.get(url, headers=headers).text

    # read all tables from html
    df_list = pd.read_html(StringIO(html_data))
    df = df_list[1]   # revenue table is usually the second

    df.columns = ["Date", "Revenue"]
    df["Revenue"] = df["Revenue"].str.replace(r'[\$,]', '', regex=True)
    df["Revenue"] = df["Revenue"].str.replace(" ", "")
    df.dropna(inplace=True)
    df = df[df["Revenue"] != ""]
    return df

# 1. Tesla Stock Data
tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="max")
tesla_data.reset_index(inplace=True)

# 2. Tesla Revenue Data
tesla_url = "https://www.macrotrends.net/stocks/charts/TSLA/tesla/revenue"
tesla_revenue = get_revenue_data(tesla_url)

# 3. GameStop Stock Data
gme = yf.Ticker("GME")
gme_data = gme.history(period="max")
gme_data.reset_index(inplace=True)

# 4. GameStop Revenue Data
gme_url = "https://www.macrotrends.net/stocks/charts/GME/gamestop/revenue"
gme_revenue = get_revenue_data(gme_url)

# 5 & 6. Graph Function
def make_graph(stock_data, revenue_data, stock_name):
    fig, ax1 = plt.subplots(figsize=(14, 8))

    # Plot stock prices
    ax1.plot(stock_data["Date"], stock_data["Close"], color="tab:blue", label="Stock Price")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Stock Price (USD)", color="tab:blue")
    ax1.tick_params(axis="y", labelcolor="tab:blue")

    # Clean revenue data
    revenue_data["Date"] = pd.to_datetime(revenue_data["Date"])
    revenue_data["Revenue"] = pd.to_numeric(revenue_data["Revenue"])

    # Plot revenue on second axis
    ax2 = ax1.twinx()
    ax2.plot(revenue_data["Date"], revenue_data["Revenue"], color="tab:orange", label="Revenue")
    ax2.set_ylabel("Revenue (USD Millions)", color="tab:orange")
    ax2.tick_params(axis="y", labelcolor="tab:orange")

    plt.title(f"{stock_name} Stock Price vs Revenue")
    plt.show()

# Tesla Dashboard
make_graph(tesla_data, tesla_revenue, "Tesla")

# GameStop Dashboard
make_graph(gme_data, gme_revenue, "GameStop")
