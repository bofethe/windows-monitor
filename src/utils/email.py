from datetime import datetime, timedelta
from dotenv import load_dotenv
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def send_email(hostname:str, msg:str, recipients:str, status:str, client='outlook'):
    '''
    Sends an email notification. For multiple recipients, 
    use a comma separated string.
    '''

    # Setup email
    print("Preparing to send email...")
    load_dotenv()
    senderaddr = os.getenv('senderaddr')
    apppw = os.getenv('apppw')
    smtp_server = {'gmail': 'smtp.gmail.com', 
                   'outlook': 'smtp.office365.com'}

    message = MIMEMultipart()
    message['From'] = senderaddr
    message['To'] = recipients
    message['Subject'] = f'Windows Monitor - {hostname} {status}'

    message.attach(MIMEText(msg, 'plain'))

    # Send the email
    try:
        with smtplib.SMTP(smtp_server[client], 587) as session:
            session.starttls()
            session.login(user=senderaddr, password=apppw)
            session.send_message(message)
        print('Email sent!')
        
    except Exception as e:
        print(f"Failed to send email: {e}")