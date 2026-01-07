from policy.sendmail import sendmail_decision

import plans.basic as basic
import plans.business as business
import plans.cloud as cloud


def evaluate_basic_sendmail(emails_sent_today, account_suspended, limit_hit_time, current_time):
    return sendmail_decision(
        basic.SENDMAIL_LIMIT,       # sendmail_limit
        emails_sent_today,
        account_suspended,
        limit_hit_time,
        current_time,
        basic.RESET_WINDOW,         # reset_window
        basic.WARNING_THRESHOLD,    # warning_threshold
        basic.PLAN_NAME             # plan_name
    )

def evaluate_business_sendmail(emails_sent_today, account_suspended, limit_hit_time, current_time):
    return sendmail_decision(
        business.SENDMAIL_LIMIT,
        emails_sent_today,
        account_suspended,
        limit_hit_time,
        current_time,
        business.RESET_WINDOW,
        business.WARNING_THRESHOLD,
        business.PLAN_NAME
    )


def evaluate_cloud_sendmail(emails_sent_today, account_suspended, limit_hit_time, current_time):
    return sendmail_decision(
        cloud.SENDMAIL_LIMIT,
        emails_sent_today,
        account_suspended,
        limit_hit_time,
        current_time,
        cloud.RESET_WINDOW,
        cloud.WARNING_THRESHOLD,
        cloud.PLAN_NAME
    )

def evaluate_sendmail(plan_module, emails_sent_today, account_suspended, limit_hit_time, current_time):
    return sendmail_decision(
        plan_module.SENDMAIL_LIMIT,
        emails_sent_today,
        account_suspended,
        limit_hit_time,
        current_time,
        plan_module.RESET_WINDOW,
        plan_module.WARNING_THRESHOLD,
        plan_module.PLAN_NAME
    )







