def login_decision(
        current_time,
        limit_hit_time,
        reset_window,
        account_suspended,
        max_limit,
        login_attempts,
        max_attempts
    loginfailed_count

):

cooldown_passed = (current_time - limit_hit_time) >= reset_window

if account_suspended:
    return (BLOCKED, "account_suspended")

if login_attempts >= max_attempts and not cooldown passed:
    return (BLOCKED, "max_limit")

if login_attempts >= max_attempts and cooldown passed:
    return (ALLOWED, "cooldown_passed")

return (ALLOWED, "normal")
