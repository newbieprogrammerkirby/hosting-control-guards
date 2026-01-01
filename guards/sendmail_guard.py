def evaluate_limit(sent_today, daily_limit):
    if sent_today < daily_limit:
        return (True, sent_today, daily_limit)
    return (False, sent_today, daily_limit)

