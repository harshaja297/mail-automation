"""import gspread
from oauth2client.service_account import ServiceAccountCredentials
import smtplib
from datetime import datetime

# ---------- GOOGLE SHEETS SETUP ----------
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

sheet = client.open("MailSystem").sheet1
data = sheet.get_all_records()

# ---------- EMAIL SETUP ----------
sender = "harshaj@royalenfield.com"
password = "vjsl uovz yloe pxla"

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)

# ---------- MAIN LOGIC ----------
for i, row in enumerate(data, start=2):  # start=2 because header row is 1

    name = row["Name"]
    email = row["Email"]
    status = row["Status"]
    send_flag = row["Send"]

    if send_flag == "Yes" and status == "Pending":

       message = f"""#Subject: RFQ Reminder

#Hello {name},

#This is a reminder to share your quotation.

#Regards,
#Harsha
"""

        server.sendmail(sender, email, message)
        print(f"✅ Sent to {name}")

        # Update Sheet (mark sent + timestamp)
        sheet.update(f"E{i}", datetime.now().strftime("%Y-%m-%d %H:%M"))

        # Optional: mark as Done
        sheet.update(f"C{i}", "Done")

server.quit()
"""

import gspread
from oauth2client.service_account import ServiceAccountCredentials
import smtplib

# ---------- GOOGLE SHEETS SETUP ----------
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "C:\\Users\\harsh\\Downloads\\credentials.json",
    scope
)
client = gspread.authorize(creds)

sheet = client.open("CONTRACT_AUTO_MAIL").sheet1
data = sheet.get_all_values()

# ---------- EMAIL SETUP ----------
sender = "harshaj@royalenfield.com"
password = "vjsl uovz yloe pxla"

to_emails = [

"harshaj@royalenfield.com",

]

cc_emails = [

]

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)

# ---------- MAIN LOOP ----------
for row in data[1:]:  # skip header

    contract = row[0]

    try:
        days = int(row[3])   # Date reacher
    except:
        continue  # skip empty rows

    subject = f"Reminder for {contract} - AutoMail"

    # ---------- CONDITIONS ----------
    if days == 30:
        body = f"Team,\n{contract} will expire in a Month\n\nRegards,\nAutoMail"

    elif days == 7:
        body = f"Team,\n{contract} will expire in a Week\n\nRegards,\nAutoMail"

    elif 1 <= days <= 6:
        body = f"Team,\n{contract} will expire in {days} Days\n\nRegards,\nAutoMail"

    elif days == 0:
        body = f"Team,\n{contract} Contract Expired Today\n\nRegards,\nAutoMail"

    else:
        continue  # skip other values

    # ---------- SEND MAIL ----------
    message = f"Subject: {subject}\n\n{body}"

    server.sendmail(sender, to_emails + cc_emails, message)
    print(f"✅ Mail sent for {contract} ({days} days)")

server.quit()