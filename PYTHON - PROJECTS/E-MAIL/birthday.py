import os
import smtplib
import datetime as dt   
import random
import pandas as pd


EMAIL = os.environ.get("MY_EMAIL")
PASSWORD = os.environ.get("MY_PASSWORD")

BASE_PATH = "PYTHON - PROJECTS/E-MAIL/" 
BIRTHDAY_FILE = BASE_PATH + "birthdates.csv" 
QUOTES_FILE = BASE_PATH + "quotes.txt" 
SMTP_PORT = 587
SMTP_MAIL = "smtp.gmail.com"
EMAIL = "mozhi.radha.2024@gmail.com"
PASSWORD = "exwelatwgwgvhjiv"
TO_EMAIL = "mozhi.infy@gmail.com"
EMAIL_TEMPLATE1 = BASE_PATH + "letter1.txt"
EMAIL_TEMPLATE2 = BASE_PATH + "letter2.txt"

EMAIL_TEMPLATES = [EMAIL_TEMPLATE1, EMAIL_TEMPLATE2]

today = dt.datetime.now()
month = today.month
year = today.year
day = today.day

print (today)

def send_email(subject, body, to_email):
    with smtplib.SMTP(SMTP_MAIL, port=SMTP_PORT) as mailer:
        mailer.starttls()
        mailer.login(user=EMAIL, password=PASSWORD)
        mailer.sendmail(from_addr=EMAIL, 
                        to_addrs=to_email, 
                        msg=f"Subject:{subject}\n\n{body}")

# with open(QUOTES_FILE, "r") as file:
#     lines = file.readlines()
#     pick_random_line = random.choice(lines)
#     print (pick_random_line)
try:
    df = pd.read_csv(BIRTHDAY_FILE)
except FileNotFoundError:
    print("BirthDay File is Not present")
else:
    for (index, row) in df.iterrows():
        # print (row)
        if row.month == month and row.day == day:
            print(f"Happy Birthday {row.person} - {row.email} - Ur Age is  {year - row.year}")
            try:
                with open(random.choice(EMAIL_TEMPLATES), "r") as file:
                    content = file.read()
                    content = content.replace("[NAME]", row.person)
                    content = content.replace("[AGE]", str(year - row.year))
                    print (content) 
            except FileNotFoundError:
                print("Email Template File is Not present")
            else:
                send_email("Happy Birthday", content, row.email)
        else:
            print(f"{row.person} - No Birthday Today")




