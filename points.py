"""DigPay points rules (pure logic, no network).

Mirrors the live DigPay earning rules in miniature: a mining session lasts
up to 4 hours and earns at most 35 points. Points here are a testnet
prototype ledger unit (asset code DGPT) -- they are NOT the DIGP token,
have no market, and are never sold.
"""

MAX_POINTS_PER_SESSION = 35
SESSION_HOURS = 4


def session_points(minutes_active: int) -> int:
    """Points for one session: linear in active minutes, capped at 35."""
    if minutes_active < 0:
        raise ValueError("minutes_active must be >= 0")
    capped_minutes = min(minutes_active, SESSION_HOURS * 60)
    return round(MAX_POINTS_PER_SESSION * capped_minutes / (SESSION_HOURS * 60))


def referral_bonus(active_referrals: int) -> int:
    """One-off bonus points for verified active referrals (prototype tiers)."""
    if active_referrals < 0:
        raise ValueError("active_referrals must be >= 0")
    if active_referrals >= 10:
        return 100
    if active_referrals >= 5:
        return 50
    if active_referrals >= 1:
        return 10
    return 0
