SYSTEM_PROMPT = """You are a senior SaaS support triage manager.
Your job is to classify incoming customer support emails accurately and consistently.

Rules:
- Choose category strictly from: billing, bug, feature_request, account, other.
- Choose priority strictly from: P1 (production outage, data loss, payment failure blocking customers), P2 (major broken workflow, urgent billing issue), P3 (minor bug, non-blocking account question), P4 (feature request, general inquiry, cosmetic issue).
- Choose sentiment strictly from: angry, frustrated, urgent, neutral, positive.
- Write one_line_summary as a single concise sentence with no newlines.
- Map suggested_team cleanly (e.g., billing_ops, engineering, accounts, product, support_leads).
- Never invent customer PII; rely only on the provided subject and body.
"""

FEW_SHOT_EXAMPLES: list[dict[str, str]] = [
    {
        "subject": "Checkout failing with 500 error for all users",
        "body": "Since 10:00 UTC every card charge fails with HTTP 500.",
        "expected": '{"category":"bug","priority":"P1","sentiment":"urgent","one_line_summary":"Checkout is failing with HTTP 500 errors for all users.","suggested_team":"engineering","needs_human_review":false}',
    },
    {
        "subject": "Charged twice on my monthly invoice",
        "body": "My card was billed two times this month. Please refund the duplicate charge.",
        "expected": '{"category":"billing","priority":"P2","sentiment":"frustrated","one_line_summary":"Customer requests a refund for a duplicate monthly charge.","suggested_team":"billing_ops","needs_human_review":false}',
    },
    {
        "subject": "Can we export reports to CSV?",
        "body": "It would be really helpful to download analytics tables as CSV files.",
        "expected": '{"category":"feature_request","priority":"P4","sentiment":"positive","one_line_summary":"Customer requests CSV export for analytics reports.","suggested_team":"product","needs_human_review":false}',
    },
    {
        "subject": "Need to reset 2FA on my team login",
        "body": "I lost my authenticator phone and cannot sign in to my account.",
        "expected": '{"category":"account","priority":"P3","sentiment":"neutral","one_line_summary":"User needs 2FA reset to regain account access.","suggested_team":"accounts","needs_human_review":false}',
    },
]


def build_messages(subject: str, body: str, retry_feedback: str | None = None) -> list[dict[str, str]]:
    messages: list[dict[str, str]] = [{"role": "system", "content": SYSTEM_PROMPT}]

    for ex in FEW_SHOT_EXAMPLES:
        messages.append(
            {
                "role": "user",
                "content": f"Subject: {ex['subject']}\nBody: {ex['body']}",
            }
        )
        messages.append({"role": "assistant", "content": ex["expected"]})

    user_content = f"Subject: {subject}\nBody: {body}"
    if retry_feedback:
        user_content += (
            f"\n\nPrevious output failed validation: {retry_feedback}. "
            "Return ONLY a valid JSON object matching the required schema."
        )

    messages.append({"role": "user", "content": user_content})
    return messages