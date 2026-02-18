import requests

from config.currency import current


def check_price(crypto):
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={crypto}{current}"

    try:
        data = requests.get(url).json()
        price = float(data["price"])
        return f"Price: {price:,.2f} {current}"
    except Exception as e:
        return f"Error: {e}"