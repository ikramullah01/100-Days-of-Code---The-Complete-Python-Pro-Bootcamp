import requests
from datetime import datetime
from requests.auth import HTTPBasicAuth


APP_ID="5157e936"
API_KEY="e15c412b06d61f70482db5a418d8842b"
API_HOST="https://trackapi.nutritionix.com"

SHEETY_API_HOST="https://api.sheety.co"
USERNAME="4a1cdd056a6064319bab90ed3ae56fa2"
PROEJCT_NAME="ikramWorkout"
SHEET_NAME="workouts"

user_input = input("Tell me which exercises you did:").lower()


headers = {
    'Content-Type': 'application/json',
    'x-app-id': APP_ID ,
    'x-app-key': API_KEY
}

data = {
    "query":user_input,
    "weight_kg":80,
    "height_cm":173,
    "age":27
}

response = requests.post(url=f"{API_HOST}/v2/natural/exercise",headers=headers,json=data)
response.raise_for_status()
exercises = response.json()["exercises"]

now = datetime.now()
date = now.strftime("%d/%m/%Y")
time = now.strftime("%H:%M:%S")

basic = HTTPBasicAuth('ikram', 'afjkaljlk43kl4jlklk234lk1;234jkjk')
headers = {"Authorization": "Bearer afjkaljlk43kl4jlklk234lk1asdfas234jkjk"}
for e in exercises:
    data_for_sheet = {
        "workout": {
            "date": date,
            "time": time,
            "exercise": e["name"].title(),
            "duration": e["duration_min"],
            "calories": e["nf_calories"]
        }
    }
    sheet_post_response = requests.post(url=f"{SHEETY_API_HOST}/{USERNAME}/{PROEJCT_NAME}/{SHEET_NAME}",
                                        json=data_for_sheet, headers=headers)
    sheet_post_response.raise_for_status()



sheet_response = requests.get(url=f"{SHEETY_API_HOST}/{USERNAME}/{PROEJCT_NAME}/{SHEET_NAME}", headers=headers)
sheet_response.raise_for_status()
sheet_data = sheet_response.json()
print(sheet_data)