def sendmail_decision(
        sendmail_limit,
        emails_sent_today,
        account_suspended,
        limit_hit_time,
        current_time,
        reset_window,
        warning_threshold,
        plan_name
):
    if account_suspended:
        return ("BLOCKED", "account_suspended")

    cooldown_passed = (current_time - limit_hit_time) >= reset_window

    if emails_sent_today >= sendmail_limit and not cooldown_passed:
        return ("BLOCKED", "sendmail_limit")

    if emails_sent_today >= sendmail_limit and cooldown_passed:
        return ("ALLOWED", "cooldown_passed")

    if emails_sent_today >= warning_threshold:
        return ("WARNING", "warning_threshold")

    return ("ALLOWED", "normal")
