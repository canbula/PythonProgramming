import re


class Emails(list):

  def __init__(self, emails):
    self.validate(emails)
    unique_emails = list(dict.fromkeys(emails))
    self.data = unique_emails
    super().__init__(unique_emails)

  @staticmethod
  def validate(emails):
    email_pattern = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    for email in emails:
      if not isinstance(email, str):
        raise ValueError("All emails must be strings.")
      if not email_pattern.match(email):
        raise ValueError(f"Invalid email address: {email}")

  def __repr__(self):
    return f"Emails({self.data!r})"

  def __str__(self):
    return f"Emails: {', '.join(self.data)}"
