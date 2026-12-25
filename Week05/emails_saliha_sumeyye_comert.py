import re


class Emails(list):
    def __init__(self, emails):
        self.validate(emails)
        self.data = list(dict.fromkeys(emails))
        super().__init__(self.data)

    @staticmethod
    def validate(emails):
        pattern = r"[\w.+-]+@[\w-]+(\.[\w-]+)+"
        for email in emails:
            if not isinstance(email, str):
                raise ValueError("Email must be a string")
            if not re.fullmatch(pattern, email):
                raise ValueError(f"Invalid email address: {email}")

    def __repr__(self):
        return f"Emails({self.data!r})"

    def __str__(self):
        return ", ".join(self.data)
