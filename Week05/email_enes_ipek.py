import re


class Emails(list):
    def __init__(self, emails=None):
        super().__init__()

        if emails is not None:
            for email in emails:
                if not self.validate(email):
                    raise ValueError(f"Invalid email: {email}")

                if email not in self:
                    self.append(email)

    @staticmethod
    def validate(email):
        if not isinstance(email, str):
            return False

        pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"
        return bool(re.fullmatch(pattern, email))

    @property
    def data(self):
        return list(self)

    def __repr__(self):
        return f"Emails({list(self)!r})"

    def __str__(self):
        return ", ".join(self)
