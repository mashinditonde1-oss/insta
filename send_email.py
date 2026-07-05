import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

# --- CONFIGURATION ---
SENDER_EMAIL = os.environ.get("SENDER_EMAIL")
SENDER_PASSWORD = os.environ.get("SENDER_PASSWORD")
RECIPIENT_EMAIL = os.environ.get("RECIPIENT_EMAIL")
VERIFICATION_URL = os.environ.get("VERIFICATION_URL")

def send_official_style_email(name, to_email):
    subject = "Action Required: Security alert for your Instagram account"
    
    # High-Fidelity HTML Template (Table-based for compatibility)
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
    </head>
    <body style="margin: 0; padding: 0; background-color: #ffffff; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
        <table border="0" cellpadding="0" cellspacing="0" width="100%" style="background-color: #ffffff;">
            <tr>
                <td align="center" style="padding: 20px 0;">
                    <table border="0" cellpadding="0" cellspacing="0" width="600" style="background-color: #ffffff; border: 1px solid #dbdbdb; border-radius: 3px;">
                        <!-- Header -->
                        <tr>
                            <td align="center" style="padding: 25px 0; border-bottom: 1px solid #efefef;">
                                <img src="https://static.cdninstagram.com/rsrc.php/v3/yS/r/aj_4-oUo91v.png" alt="Instagram" width="120" style="display: block;">
                            </td>
                        </tr>

                        <!-- Body -->
                        <tr>
                            <td style="padding: 40px 50px;">
                                <h1 style="margin: 0 0 20px; font-size: 18px; font-weight: 600; color: #262626;">Hi {name},</h1>
                                <p style="margin: 0 0 25px; font-size: 14px; line-height: 22px; color: #262626;">
                                    We noticed a login to your account from a device you don't usually use. To ensure your account is safe, we need you to verify your identity.
                                </p>
                                
                                <!-- Action Button -->
                                <table border="0" cellpadding="0" cellspacing="0" style="margin-bottom: 30px;">
                                    <tr>
                                        <td align="center" bgcolor="#0095f6" style="border-radius: 8px;">
                                            <a href="{VERIFICATION_URL}" target="_blank" style="padding: 12px 24px; font-size: 14px; font-weight: 700; color: #ffffff; text-decoration: none; display: inline-block;">
                                                Verify Your Account
                                            </a>
                                        </td>
                                    </tr>
                                </table>

                                <p style="margin: 0; font-size: 12px; line-height: 18px; color: #8e8e8e;">
                                    If this wasn't you, someone may have your password. Please <a href="https://help.instagram.com/" style="color: #00376b; text-decoration: none;">secure your account immediately</a>.
                                </p>
                            </td>
                        </tr>

                        <!-- Footer -->
                        <tr>
                            <td align="center" bgcolor="#fafafa" style="padding: 30px 50px; border-top: 1px solid #efefef;">
                                <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/7/7b/Meta_Platforms_Inc._logo.svg/1280px-Meta_Platforms_Inc._logo.svg.png" alt="from Meta" width="50" style="display: block; margin-bottom: 15px; opacity: 0.5;">
                                <p style="margin: 0; font-size: 11px; color: #8e8e8e;">
                                    © Instagram. Meta Platforms, Inc., 1601 Willow Road, Menlo Park, CA 94025
                                </p>
                                <p style="margin: 10px 0 0; font-size: 11px; color: #8e8e8e;">
                                    This message was sent to <span style="color: #00376b;">{to_email}</span> and intended for your account.
                                </p>
                            </td>
                        </tr>
                    </table>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """

    message = MIMEMultipart("alternative")
    message["Subject"] = subject
    message["From"] = f"Instagram <{SENDER_EMAIL}>"
    message["To"] = to_email
    message.attach(MIMEText(html, "html"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, to_email, message.as_string())
        print(f"✅ Official-style email sent to {to_email}")
    except Exception as e:
        print(f"❌ Failed: {e}")

if __name__ == "__main__":
    if not SENDER_PASSWORD or SENDER_PASSWORD == "YOUR_APP_PASSWORD_HERE":
        print("Error: Please set SENDER_PASSWORD in your .env file.")
    else:
        # Test sending to yourself
        send_official_style_email("User", RECIPIENT_EMAIL)
