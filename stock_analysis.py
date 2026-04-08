import yfinance as yf
import matplotlib.pyplot as plt

stock = input("Enter stock symbol (e.g., AAPL): ")

data = yf.download(stock, start="2023-01-01", end="2024-01-01")

data['MA50'] = data['Close'].rolling(window=50).mean()
data['MA200'] = data['Close'].rolling(window=200).mean()

plt.figure(figsize=(10,5))
plt.plot(data['Close'], label='Close Price')
plt.plot(data['MA50'], label='50-Day MA')
plt.plot(data['MA200'], label='200-Day MA')

plt.title(f"{stock} Stock Analysis")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()

plt.savefig(f"{stock}_analysis.png")  # saves image
plt.show()