from utils import users,email

# define hostname and status
hostname = "MyWindowsPC" #TODO - update with actual hostname
recipients = "recipient1@example.com, recipient2@example.com" #TODO - update with actual recipient email address
_status = "Server Down"

# get signed in users
signed_in_users = users.get_signed_in_accounts()

# send email notification
msg = f"The machine {hostname} is going offline with the following users active:\n\n{signed_in_users}"
email.send_email(hostname, msg, recipients, _status)