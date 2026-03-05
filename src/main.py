import json
from pathlib import Path

from src.engine.decision_gate import should_enter
from src.engine.executor_stub import submit_order
from src.engine.regime import classify_regime
from src.engine.risk_rules import hard_risk_ok


def load_cfg() -> dict:
    p = Path("config/config.local.json")
    if not p.exists():
        p = Path("config/config.example.json")
    return json.loads(p.read_text(encoding="utf-8"))


def run_once() -> dict:
    cfg = load_cfg()

    # demo signals
    regime = classify_regime(23.0, 1.3, [1.0, 1.2, 1.1, 1.4], 0.4, 1.1)
    ok_risk, reason_risk = hard_risk_ok(
        leverage=cfg["risk"]["max_leverage"],
        position_risk_pct=cfg["risk"]["position_risk_pct"],
        regime=regime,
        allow_event_entries=cfg["gate"]["allow_event_entries"],
    )
    if not ok_risk:
        return {"status": "blocked", "reason": reason_risk, "regime": regime}

    ok_gate, reason_gate = should_enter(signal_score=0.72, min_score=0.65)
    if not ok_gate:
        return {"status": "blocked", "reason": reason_gate, "regime": regime}

    if not cfg["mode"]["kr_live"]:
        return {"status": "paper_only", "regime": regime}

    return submit_order("005930", "buy", qty=1, price=None)


if __name__ == "__main__":
    print(run_once())
