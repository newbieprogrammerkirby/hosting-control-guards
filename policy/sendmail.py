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
    cooldown_passed = current_time - limit_hit_time >= reset_window

    if account_suspended:
        return ("BLOCKED", "account_suspended")

    if emails_sent_today >= sendmail_limit and not cooldown_passed:
        return ("BLOCKED", "sendmail_limit")

    if plan_name == "business" or plan_name == "cloud":
        if emails_sent_today >= sendmail_limit:
            return ("ALLOWED", "cooldown_passed")
        return("ALLOWED", "normal")


    if emails_sent_today >= warning_threshold:
        return ("WARNING", "warning_threshold")

    return ("ALLOWED", "normal")

