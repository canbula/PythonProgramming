import re


class Emails(list):

    def __init__(self, emails):
        super().__init__()

        for email in emails:
            self.validate(email)

            if email not in self:
                self.append(email)

        self.data = self

    @staticmethod
    def validate(email):
        pattern = r"[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+"

        if not isinstance(email, str) or not re.fullmatch(pattern, email):
            raise ValueError("Invalid email address")

    def __repr__(self):
        return f"Emails({list(self)!r})"

    def __str__(self):
        return ", ".join(self)
