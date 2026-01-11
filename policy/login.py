def login_decision(
    max_attempts,
    login_attempts,
    account_suspended,
    lock_start_time,
    current_time,
    lock_duration,
    warning_threshold
):

    lock_passed = (current_time - lock_start_time) >= lock_duration

    if account_suspended:
        return ("BLOCKED", "account_suspended")


    if login_attempts >= max_attempts and not lock_passed:
        return ("BLOCKED", "login_locked")

    if login_attempts >= max_attempts and lock_passed:
        return ("ALLOWED", "lock_expired")

    if login_attempts >= warning_threshold:
        return ("WARNING", "near_lock")

    return ("ALLOWED", "normal")
