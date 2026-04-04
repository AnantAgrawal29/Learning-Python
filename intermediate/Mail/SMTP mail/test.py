import smtplib
import random
import datetime as dt
from email.mime.text import MIMEText

my_email = "gigahello2021@gmail.com"
password = "nawhuakvlarshfiq"

now = dt.datetime.now()
day_of_week = now.weekday()
# print(now.year, now.month, now.weekday(), now.minute, now.second)

if day_of_week == now.weekday():
    with open("quotes.txt", mode="r", encoding="utf-8") as file:
        quotes = file.read().split("\n")

    quote = random.choice(quotes)

    msg = MIMEText(f"Subject: Quote of {day_of_week}\n\n{quote}", _charset="utf-8")

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs="agrawalanant2021@gmail.com",
            msg=msg.as_string(),
        )
