import requests


def get_rate(data, currency):
    """Return the rate for `currency` from an open.er-api.com response, or None."""
    return data.get("rates", {}).get(currency.upper())


def convert(amount, rate):
    """Convert `amount` using `rate`, rounded to 2 decimals."""
    return round(amount * rate, 2)


def make_row(timestamp, pair, rate):
    """Build one CSV line: timestamp,pair,rate followed by a newline."""
    return f"{timestamp},{pair},{rate}\n"


def fetch_url(url):
    try:
        res = requests.get(url, timeout=1)
        res.raise_for_status()
        return res.json()
    except Exception as e:
        print(e)
