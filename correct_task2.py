# Write your corrected implementation for Task 2 here.
# Do not modify `task2.py`.
def count_valid_emails(emails):
    """
    I count valid email addresses in the input list.

    - I ignores non-string values
    - I make sure it requires exactly one '@'
    - I make sure it requires non-empty local and domain parts
    -I make sure it requires a dot in the domain part
    """
    count = 0

    for email in emails:
        if not isinstance(email, str):
            continue

        email = email.strip()
        if not email:
            continue

        # I perform basic structural validation
        if email.count("@") != 1:
            continue

        local, domain = email.split("@")

        if not local or not domain:
            continue

        if "." not in domain:
            continue

        count += 1

    return count