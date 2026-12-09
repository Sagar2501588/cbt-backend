
from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()

client = Client(
    os.getenv("TWILIO_ACCOUNT_SID"),
    os.getenv("TWILIO_AUTH_TOKEN")
)

account = client.api.accounts(
    os.getenv("TWILIO_ACCOUNT_SID")
).fetch()

print("AUTHENTICATION SUCCESS:", account.friendly_name)
