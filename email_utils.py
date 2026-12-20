"""Password-reset delivery for the Part 14 lite implementation.

This project intentionally does not use an external email service. In
development, the reset link is printed in the server terminal so the complete
forgot-password flow can still be tested. Outside development, the link is
never printed; connect a real email provider before enabling password reset
for public users.
"""

from urllib.parse import quote

from config import settings


async def send_password_reset_email(
    to_email: str,
    username: str,
    token: str,
) -> None:
    """Deliver a reset link through the development console.

    The function keeps the same name and async shape as an email sender, so a
    real provider can replace this implementation later without changing the
    forgot-password endpoint or its background-task test.
    """
    if settings.environment.lower() != "development":
        print(
            "Password reset requested, but no email provider is configured; "
            "the reset link was not printed outside development."
        )
        return

    reset_url = (
        f"{settings.frontend_url.rstrip('/')}/reset-password"
        f"?token={quote(token, safe='')}"
    )
    print(
        "\n"
        "================ PASSWORD RESET (DEVELOPMENT ONLY) ================\n"
        f"User: {username} <{to_email}>\n"
        f"Reset link: {reset_url}\n"
        f"Expires in: {settings.reset_token_expire_minutes} minutes\n"
        "===================================================================\n",
        flush=True,
    )
