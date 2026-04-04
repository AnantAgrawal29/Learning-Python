##################### Extra Hard Starting Project ######################
import pandas
import smtplib
import datetime as dt
import random

my_email = "gigahello2021@gmail.com"
password = "nawhuakvlarshfiq"

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv
data = pandas.read_csv("birthdays.csv")
now = dt.datetime.now()
for index, d in data.iterrows():
    if d.month == now.month and d.day == now.day:
        # 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
        rand_letter = f"letter_templates/letter_{random.randint(1,3)}.txt"
        with open(rand_letter, mode="r") as file:
            letter = file.read().replace("[NAME]", d.fname)
        # 4. Send the letter generated in step 3 to that person's email address.
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=my_email, password=password)
            connection.sendmail(
                from_addr=my_email,
                to_addrs=d.email,
                msg=f"Subject:Happy Birthday\n\n{letter}",
            )
