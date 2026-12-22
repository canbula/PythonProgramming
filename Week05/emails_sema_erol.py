import re


class Emails(list):
    EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$")

    def __init__(self, emails):
        self.data = self.validate(emails)
        super().__init__(self.data)

    @staticmethod
    def validate(emails):
        unique = []
        for email in emails:
            if not isinstance(email, str):
                raise ValueError(f"Email must be a string: {email!r}")
            if not Emails.EMAIL_PATTERN.match(email):
                raise ValueError(f"Invalid email address: {email!r}")
            if email not in unique:
                unique.append(email)
        return unique

    def __repr__(self):
        return f"Emails({self.data!r})"

    def __str__(self):
        return ", ".join(self.data)
