from statistics import median


def classify_regime(adx14: float, atr14: float, atr_20d_series: list[float], vol_rank: float, move_over_atr: float) -> str:
    atr_med = median(atr_20d_series) if atr_20d_series else atr14
    if vol_rank >= 0.90 or move_over_atr > 2.5:
        return "EVENT"
    if adx14 > 25 and atr14 > atr_med:
        return "TREND"
    return "RANGE"
