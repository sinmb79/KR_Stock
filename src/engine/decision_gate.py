def should_enter(signal_score: float, min_score: float = 0.65) -> tuple[bool, str]:
    if signal_score < min_score:
        return False, f"score_below:{signal_score:.2f}<{min_score:.2f}"
    return True, "ok"
