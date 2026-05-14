
async def send_otp_template(otp: str) -> str:
    return f"""
    <html>
    <body style="margin:0; padding:0; background-color:#f2f3f5; font-family:Arial, sans-serif;">
        <table align="center" width="100%" cellpadding="0" cellspacing="0">
            <tr>
                <td>
                    <table align="center" width="500" cellpadding="20" cellspacing="0" style="background:#ffffff; margin-top:40px; border-radius:8px;">
                        <tr>
                            <td align="center">
                                <h2 style="margin:0; color:#333;">Verify Your Account</h2>
                            </td>
                        </tr>

                        <tr>
                            <td>
                                <p style="font-size:14px; color:#555;">
                                    Use the following OTP to complete your verification:
                                </p>

                                <p style="font-size:28px; font-weight:bold; text-align:center; letter-spacing:6px; color:#4CAF50;">
                                    {otp}
                                </p>

                                <p style="font-size:13px; color:#777; text-align:center;">
                                    Valid for 5 minutes
                                </p>

                                <p style="font-size:12px; color:#999; margin-top:30px;">
                                    If you did not request this, please ignore this email.
                                </p>
                            </td>
                        </tr>
                    </table>

                    <p style="text-align:center; font-size:11px; color:#aaa; margin-top:10px;">
                        © 2026 Orbit
                    </p>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """

async def send_invite_template(org_name: str,token: str, invite_link: str, inviter_name: str | None = None) -> str:
    inviter_text = f"{inviter_name} has invited you to join" if inviter_name else "You’ve been invited to join"
    expiry_line = (
        f"This invite link is valid for 3 days."
    )
    return f"""
    <html>
    <body style="margin:0; padding:0; background-color:#f2f3f5; font-family:Arial, sans-serif;">
        <table align="center" width="100%" cellpadding="0" cellspacing="0">
            <tr>
                <td>
                    <table align="center" width="500" cellpadding="20" cellspacing="0" style="background:#ffffff; margin-top:40px; border-radius:8px;">
                        
                        <tr>
                            <td align="center">
                                <h2 style="margin:0; color:#333;">Organization Invitation</h2>
                            </td>
                        </tr>

                        <tr>
                            <td>
                                <p style="font-size:14px; color:#555;">
                                    {inviter_text} <strong>{org_name}</strong>.{token}
                                </p>

                                <p style="font-size:14px; color:#555;">
                                    Click the button below to accept the invitation and join the organization.
                                </p>

                                <div style="text-align:center; margin:30px 0;">
                                    <a href="{invite_link}" 
                                       style="background-color:#4CAF50; color:#ffffff; padding:12px 24px; 
                                              text-decoration:none; border-radius:6px; font-size:14px; display:inline-block;">
                                        Join Organization
                                    </a>
                                </div>

                                <p style="font-size:12px; color:#777; text-align:center;">
                                    Or copy and paste this link into your browser:
                                </p>

                                <p style="font-size:12px; color:#4CAF50; word-break:break-all; text-align:center;">
                                    {invite_link}
                                </p>
                                <p style="font-size:12px; color:#777; text-align:center; margin-top:20px;">
                                    {expiry_line}
                                </p>

                                <p style="font-size:12px; color:#999; margin-top:30px;">
                                    This invite link may expire. If you weren’t expecting this, you can safely ignore this email.
                                </p>
                            </td>
                        </tr>
                    </table>

                    <p style="text-align:center; font-size:11px; color:#aaa; margin-top:10px;">
                        © 2026 Orbit
                    </p>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """

async def send_reset_password_template(reset_link: str) -> str:
    """Reset password template"""
    return f"""
    <html>
    <body style="margin:0; padding:0; background-color:#f2f3f5; font-family:Arial, sans-serif;">
        <table align="center" width="100%" cellpadding="0" cellspacing="0">
            <tr>
                <td>
                    <table align="center" width="500" cellpadding="20" cellspacing="0"
                        style="background:#ffffff; margin-top:40px; border-radius:8px;">

                        <tr>
                            <td align="center">
                                <h2 style="margin:0; color:#333;">Reset Your Password</h2>
                            </td>
                        </tr>

                        <tr>
                            <td>
                                <p style="font-size:14px; color:#555;">
                                    We received a request to reset your password.
                                </p>

                                <p style="font-size:14px; color:#555;">
                                    Click the button below to choose a new password.
                                </p>

                                <div style="text-align:center; margin:30px 0;">
                                    <a href="{reset_link}"
                                       style="background-color:#4CAF50; color:#ffffff; padding:12px 24px;
                                              text-decoration:none; border-radius:6px; font-size:14px; display:inline-block;">
                                        Reset Password
                                    </a>
                                </div>

                                <p style="font-size:12px; color:#777; text-align:center;">
                                    Or copy and paste this link into your browser:
                                </p>

                                <p style="font-size:12px; color:#4CAF50; word-break:break-all; text-align:center;">
                                    {reset_link}
                                </p>

                                <p style="font-size:12px; color:#777; text-align:center; margin-top:20px;">
                                    This password reset link is valid for 30 minutes.
                                </p>

                                <p style="font-size:12px; color:#999; margin-top:30px;">
                                    If you did not request a password reset, you can safely ignore this email.
                                    Your password will remain unchanged.
                                </p>
                            </td>
                        </tr>
                    </table>

                    <p style="text-align:center; font-size:11px; color:#aaa; margin-top:10px;">
                        © 2026 Orbit
                    </p>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """