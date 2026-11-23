"""Caso sintetico per reverse engineering. Non contiene policy INSIA."""


def process_requests(requests: list[dict], limit: int = 3, window_seconds: int = 60) -> list[dict]:
    history: dict[str, list[int]] = {}
    results: list[dict] = []
    for request in requests:
        user = request['user']
        timestamp = request['timestamp']
        seen = history.setdefault(user, [])
        if seen and timestamp < seen[-1]:
            raise ValueError('timestamps per user must be nondecreasing')
        seen[:] = [time for time in seen if time > timestamp - window_seconds]
        quota = limit * (2 if request.get('premium', False) else 1)
        allowed = len(seen) < quota
        retry_after = 0 if allowed else seen[0] + window_seconds - timestamp
        if allowed:
            seen.append(timestamp)
        results.append({'user': user, 'timestamp': timestamp,
                        'allowed': allowed, 'retry_after': retry_after})
    return results
