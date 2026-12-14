"""Synthetic data generator for paper-only system (enhanced v176)."""
import pandas as pd
import numpy as np

def generate_synthetic_data(n: int = 200, asset_class: str = "major") -> pd.DataFrame:
    np.random.seed(42 + hash(asset_class) % 1000)
    dates = pd.date_range("2024-01-01", periods=n, freq="h")
    vol_scale = {
        "stable": 0.001,
        "major": 0.015,
        "mid_alt": 0.025,
        "defi": 0.03,
        "high_vol": 0.045,
        "meme": 0.06,
        "perp": 0.02,
        "layer1": 0.02,
        "layer2": 0.028,
    }.get(asset_class, 0.02)
    price = 100 * np.exp(np.cumsum(np.random.normal(0, vol_scale, n)))
    high = price * (1 + np.abs(np.random.normal(0, vol_scale * 0.5, n)))
    low = price * (1 - np.abs(np.random.normal(0, vol_scale * 0.5, n)))
    volume = np.random.lognormal(10, 1.2 if asset_class in ("meme", "high_vol") else 1, n)
    df = pd.DataFrame({
        "timestamp": dates,
        "open": price,
        "high": high,
        "low": low,
        "close": price,
        "volume": volume
    })
    return df
