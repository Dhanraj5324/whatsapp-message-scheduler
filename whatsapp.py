import pywhatkit as whatsapp
import datetime

phone = "+918374461326"
message = "Hello Sudha"

now = datetime.datetime.now()
hour = now.hour
minute = now.minute + 1

whatsapp.sendwhatmsg(
    phone,
    message,
    hour,
    minute,
    wait_time=20,
    tab_close=True,
    close_time=10
)

print("Message scheduled successfully!")