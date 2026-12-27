import re


class Emails(list):
    """A list of unique, syntactically valid email addresses."""

    def __init__(self, emails):
        super().__init__()
        for email in emails:
            self.validate(email)
            if email not in self:
                self.append(email)

    @property
    def data(self):
        """Expose the same list through the data attribute."""
        return self

    @staticmethod
    def validate(email):
        """Raise ValueError when the email address is not valid."""
        # Require a local part, one @, and a domain ending in a dotted suffix.
        pattern = (
            r"[A-Za-z0-9_+%-]+(?:\.[A-Za-z0-9_+%-]+)*@"
            r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*"
            r"(?:\.[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)*\.[A-Za-z]{2,}"
        )
        if not isinstance(email, str) or re.fullmatch(pattern, email) is None:
            raise ValueError("Invalid email address")
        return True

    def __repr__(self):
        return f"Emails({list(self)!r})"

    def __str__(self):
        return ", ".join(self)
