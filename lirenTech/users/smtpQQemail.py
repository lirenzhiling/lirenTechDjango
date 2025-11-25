import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random

def sendEmail(user_email="38040702@qq.com"):
    host_server='smtp.qq.com'

    sender='2430605716@qq.com'

    code='rkywcuyagrezecdg'

    password=random.randint(1000,9999)

    smtp=smtplib.SMTP_SSL(host_server)

    smtp.login(sender,code)


    msg=MIMEMultipart()
    msg["From"]=sender
    msg["To"]=user_email
    msg["Subject"]="【利刃科技】账号注册"
    msg.attach(MIMEText(f"【利刃科技】你的验证码为{password}"))
    smtp.sendmail(sender,user_email,msg.as_string())
    return password



