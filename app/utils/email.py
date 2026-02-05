import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_welcome_email(email_to: str, full_name: str):
    # Configuration
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587
    SMTP_USER = "ttanjil276@gmail.com"  # আপনার আসল জিমেইল
    SMTP_PASSWORD = "dayu cyia cwyk nsjt"  # আপনার জেনারেট করা অ্যাপ পাসওয়ার্ড

    # Email Content
    subject = "📚 Welcome to our Library Management System!"
    
    html_content = f"""
    <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px;">
                <h2 style="color: #2c3e50;">Hello, {full_name}!</h2>
                <p>Welcome to <b>LMS Platform</b>. Your account is now active.</p>
                <p>You can now:</p>
                <ul>
                    <li>Search and borrow books.</li>
                    <li>Manage your library activities.</li>
                </ul>
                <p>Happy Reading!</p>
                <br>
                <p>Best Regards,<br><b>LMS Team</b></p>
            </div>
        </body>
    </html>
    """

    # Message Setup
    msg = MIMEMultipart()
    msg['From'] = f"Library Management System <{SMTP_USER}>"
    msg['To'] = email_to
    msg['Subject'] = subject
    msg.attach(MIMEText(html_content, 'html'))

    # Sending Process
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()
        print(f"✅ Success: Welcome email sent to {email_to}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")