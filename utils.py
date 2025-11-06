from datetime import datetime
import smtplib
import requests


def near_me(my_lat , my_long):
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])
    
    if my_lat - 5 <= iss_latitude <= my_lat + 5 and my_long - 5 <= iss_longitude <= my_long + 5:
        return True
    
    return False

def is_dark(parameters):
    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    
    sunrise = datetime.strptime(data["results"]["sunrise"] , "%Y-%m-%dT%H:%M:%S+00:00").time()
    sunset = datetime.strptime(data["results"]["sunset"] , "%Y-%m-%dT%H:%M:%S+00:00").time()

    time_now = datetime.now().time()
    
    if sunset <= time_now <= sunrise:
        return True
    
    return False

def send_mail(sender , password , reciver , subject,msg):
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=send_mail, password=password)
        connection.sendmail(
            from_addr=sender,
            to_addrs=reciver,
            msg=f"Subject:{subject}\n\n{msg}"
        )
        print("message sent")