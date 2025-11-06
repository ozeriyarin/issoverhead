from time import time
from utils import near_me , is_dark , send_mail

MY_LAT = 31.899958 
MY_LONG = 35.018927
SENDER_EMAIL = "ozeriyarin975@gmail.com"
PASSWORD =  "xeac zskj kshb kkij"
RECIVER_EMAIL = "ozeriyarin84@gmail.com"


parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}

while True:
    time.sleep(60)
    if near_me(MY_LAT ,MY_LONG) and is_dark(parameters):
        send_mail(
            sender=SENDER_EMAIL,
            password=PASSWORD,
            reciver=RECIVER_EMAIL,
            subject="Look Up👆",
            msg="The ISS is above you in the sky."
        )




