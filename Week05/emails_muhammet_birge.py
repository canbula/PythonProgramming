class Emails(list):
    """A list of unique, valid email addresses."""

    def __init__(self, emails):
        self.data = self.validate(emails)
        super().__init__(self.data)

    @staticmethod
    def validate(emails):
        """Checks every email and removes duplicates (keeps the first one)."""
        unique = []
        for email in emails:
            if not isinstance(email, str):
                raise ValueError("Email must be a string")
            if email.count("@") != 1:
                raise ValueError(f"Invalid email address: {email}")
            user, domain = email.split("@")
            if not user or "." not in domain or domain.startswith(".") or domain.endswith("."):
                raise ValueError(f"Invalid email address: {email}")
            if email not in unique:
                unique.append(email)
        return unique

    def __repr__(self):
        return f"Emails({self.data!r})"

    def __str__(self):
        return ", ".join(self.data)
