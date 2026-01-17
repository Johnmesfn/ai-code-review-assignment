def count_valid_emails(emails):
    if not emails:
        return 0

    count = 0

    for email in emails:
        if not isinstance(email, str):
            continue

        email = email.strip()

        if (
            email.count("@") == 1 and
            "." in email.split("@")[1]
        ):
            count += 1

    return count
