def hard_risk_ok(leverage: float, position_risk_pct: float, regime: str, allow_event_entries: bool = False) -> tuple[bool, str]:
    if leverage > 1.0:
        return False, "max_leverage_exceeded"
    if position_risk_pct > 0.05:
        return False, "position_risk_too_high"
    if regime == "EVENT" and not allow_event_entries:
        return False, "event_blocked"
    return True, "ok"
