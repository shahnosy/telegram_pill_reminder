import os
import requests
import datetime

token = os.environ["TELEGRAM_TOKEN"]
chat_id = os.environ["TELEGRAM_CHAT_ID"]

today = datetime.date.today()
start = datetime.date(2026, 12,11)
days_passed = (today - start).days
if days_passed % 5 == 0:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    params = {"chat_id": chat_id, "text": "Take your Vitamin D today!"}
    response = requests.get(url, params=params, timeout=10)
    data = response.json()
    if data["ok"]:
        print(data["result"]["text"])
    else:
        print("Failed to send message:", data)
else:
    print('not a pill day')