from datetime import datetime


def submit_order(symbol: str, side: str, qty: int, price: float | None = None) -> dict:
    # Public safe stub: no real broker call.
    return {
        "status": "stubbed",
        "ts": datetime.now().isoformat(timespec="seconds"),
        "symbol": symbol,
        "side": side,
        "qty": qty,
        "price": price,
    }
