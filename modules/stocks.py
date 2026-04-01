import yfinance as yf
from datetime import datetime


def get_stock_data(stocks: dict) -> list[dict]:
    """
    Fetch current price, previous close, change %, and direction
    for each ticker in the stocks dict {ticker: display_name}.
    Falls back to an error card if yfinance fails for a ticker.
    """
    results = []
    for ticker, name in stocks.items():
        try:
            t = yf.Ticker(ticker)
            fi = t.fast_info
            price = fi.last_price
            prev = fi.previous_close

            if price is None or prev is None:
                raise ValueError("Missing price data")

            change_amt = price - prev
            change_pct = (change_amt / prev) * 100
            direction = "up" if change_amt >= 0 else "down"

            # Silver futures trade in oz (USD); show 2 decimal places
            decimals = 4 if ticker in ("SI=F",) else 2

            results.append({
                "ticker":     ticker if ticker != "SI=F" else "SILVER",
                "name":       name,
                "price":      round(price, decimals),
                "change_amt": round(change_amt, decimals),
                "change_pct": round(change_pct, 2),
                "direction":  direction,
                "error":      False,
            })
        except Exception as exc:
            results.append({
                "ticker":    ticker if ticker != "SI=F" else "SILVER",
                "name":      name,
                "price":     None,
                "change_amt": None,
                "change_pct": None,
                "direction": "flat",
                "error":     True,
                "error_msg": str(exc),
            })

    return results
