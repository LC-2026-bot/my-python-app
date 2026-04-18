import yfinance as yf
import requests
import time
from datetime import datetime

TICKER = "YARIY"
THRESHOLD = 29.0

BOT_TOKEN = "PASTE_YOUR_BOT_TOKEN"
CHAT_ID = 123456789

def send(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def get_price():
    try:
        return float(yf.Ticker(TICKER).fast_info["lastPrice"])
    except:
        return None

print("🚀 Bot started...")

while True:
    price = get_price()
    now = datetime.now().strftime("%H:%M:%S")

    print(now, price)

    if price and price < THRESHOLD:
        send(f"📉 ALERT {TICKER}: {price}")

    time.sleep(900)
