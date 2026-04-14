import random
import time
import requests

URL = "http://127.0.0.1:8000/usage/"

while True:
    data = {
        "user_id": 1,
        "app_name": random.choice(["Instagram", "YouTube", "WhatsApp"]),
        "time_spent": random.randint(10, 300)
    }

    res = requests.post(URL, json=data)
    print(res.json())

    time.sleep(5)