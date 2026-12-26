import re


class Emails(list):

    PATTERN = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")

    def __init__(self, emails):
        super().__init__(emails)
        self.validate()
        self.data = list(dict.fromkeys(self))
        self[:] = self.data

    def validate(self):
        for email in self:
            if not isinstance(email, str):
                raise ValueError(f"Email must be a string: {email!r}")
            if not self.PATTERN.fullmatch(email):
                raise ValueError(f"Invalid email address: {email!r}")

    def __repr__(self):
        return f"Emails({self.data!r})"

    def __str__(self):
        return ", ".join(self.data)
