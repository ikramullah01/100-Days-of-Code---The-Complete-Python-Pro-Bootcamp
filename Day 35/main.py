import requests

api_key = "160e3bb1a25ed0309ccc1b07b3d61691"
my_lat = 1.485368
my_long = 103.761818

params = {
    "lat":my_lat,
    "lon":my_long,
    "appid":api_key,
    "cnt":4,
    "units":"metric"
}

response = requests.get("http://api.openweathermap.org/data/2.5/forecast",params=params)
response.raise_for_status()

weather_data = response.json()

will_rain = False
for list_item in weather_data["list"]:
    # print(list_item["weather"])
    for weather in list_item["weather"]:
        if weather["id"] < 700:
            will_rain = True
if will_rain:
    print("Bring an umbrella")

