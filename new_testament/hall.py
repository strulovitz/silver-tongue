"""Anonymous calendar arithmetic. Never infers an opt-in from an invitation."""
from collections import Counter
from datetime import timedelta


def clock(history, today, required=12, days=14):
    """Daily observed sets of anonymous ids. Missing day breaks local proof."""
    if required < 1 or days < 1:
        raise ValueError('Invalid clock')
    streaks = Counter()
    for i in reversed(range(days)):
        current = history.get(today - timedelta(days=i), set())
        if not isinstance(current, (set, frozenset)):
            raise ValueError('Need a set of anonymous chair IDs')
        streaks = Counter({k: streaks[k] + 1 for k in current})
    lengths = sorted(streaks.values(), reverse=True)
    remaining = days-lengths[required-1] if len(lengths) >= required else None
    return {'today': len(lengths), 'continuous': lengths.count(days),
            'earliest_calendar_check': today + timedelta(days=remaining) if remaining is not None else None}


def release_blockers(evidence, required):
    """Only literal true is a pass. A nonempty error string is not a pass."""
    return [name for name in required if evidence.get(name) is not True]
