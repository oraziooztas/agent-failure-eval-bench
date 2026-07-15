"""Early-warning metric helpers."""


def lead_time(onset_turn, alert_turn):
    """Return positive turns of warning before onset."""
    if onset_turn is None or alert_turn is None:
        return None
    return onset_turn - alert_turn


def early_warning_hit(onset_turn, alert_turn, k):
    """Return whether alert_turn falls inside the early-warning window."""
    lead = lead_time(onset_turn, alert_turn)
    if lead is None:
        return False
    return 0 <= lead < k

