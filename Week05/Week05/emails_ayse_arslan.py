class Emails(list):

    def __init__(self, emails):
        super().__init__(self._prepare_emails(emails))

    @staticmethod
    def _is_valid_email(email):
        if not isinstance(email, str):
            return False

        if email.count("@") != 1:
            return False

        _, domain = email.split("@")

        return "." in domain

    @classmethod
    def _prepare_emails(cls, emails):
        valid_emails = []
        seen_emails = set()

        for email in emails:
            if not cls._is_valid_email(email):
                raise ValueError(f"Invalid email address: {email!r}")

            if email not in seen_emails:
                valid_emails.append(email)
                seen_emails.add(email)

        return valid_emails
