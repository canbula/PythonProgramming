class Emails(list):
    """A list which contains only valid and unique email addresses."""

    def __init__(self, emails):
        self.data = []
        for email in emails:
            self.validate(email)
            if email not in self.data:
                self.data.append(email)
        super().__init__(self.data)

    @staticmethod
    def validate(email):
        if not isinstance(email, str):
            raise ValueError(f"Email must be a string: {email!r}")
        # There must be exactly one @ and no whitespace in the address.
        if email.count("@") != 1 or any(char.isspace() for char in email):
            raise ValueError(f"Invalid email address: {email!r}")
        username, domain = email.split("@")
        # The domain needs a dot, and no part of it can be empty.
        parts = domain.split(".")
        if not username or len(parts) < 2 or "" in parts:
            raise ValueError(f"Invalid email address: {email!r}")

    def __repr__(self):
        return f"Emails({self.data!r})"

    def __str__(self):
        return "\n".join(self.data)
