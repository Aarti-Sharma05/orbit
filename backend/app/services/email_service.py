from email.mime.text import MIMEText
import aiosmtplib 

class EmailService():

    def __init__(self,smtp_host,smtp_port,smtp_email,smtp_password):
        self.smtp_host = smtp_host
        self.smtp_port = smtp_port
        self.smtp_email = smtp_email
        self.smtp_password = smtp_password

    async def send_email(self,to: str, subject: str,body : str):
        message = MIMEText(body,"html")
        message["From"] = self.smtp_email
        message["To"] = to
        message["Subject"] = subject

        await aiosmtplib.send(
            message,
            port= self.smtp_port,
            username=self.smtp_email,
            hostname=self.smtp_host,
            password=self.smtp_password,
            start_tls= True
        )