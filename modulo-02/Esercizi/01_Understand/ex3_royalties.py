RATE_PER_STREAM = 0.004  # euro
MIN_PAYOUT = 10.0         # euro
MIN_DURATION = 30         # seconds


def calculate_monthly_payout(streams, carried_over=0.0):
    """Calculate an artist's monthly payout from the month's streams.

    Each stream is a dict with: user_id, track_id, date (YYYY-MM-DD), seconds.
    Returns the amount to pay now and the amount carried over to next month.
    """
    valid = [s for s in streams if s['seconds'] > MIN_DURATION]
    amount = len(valid) * RATE_PER_STREAM + carried_over

    if amount < MIN_PAYOUT:
        return {'payout': 0.0, 'carried_over': amount}
    return {'payout': round(amount, 2), 'carried_over': 0.0}
