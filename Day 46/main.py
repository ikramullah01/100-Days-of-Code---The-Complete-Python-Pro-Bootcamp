import requests
from bs4 import BeautifulSoup
import pprint

URL = "https://www.billboard.com/charts/hot-100/"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"}

# date = input("what year you would like to travel to in YYY-MM-DD format:")
date = "2021-01-02"

response = requests.get(url=f"{URL}{date}", headers=headers)
response.encoding = 'UTF-8'

soup = BeautifulSoup(response.text,"html.parser")
# songs = soup.find(name="h3",attrs={"id":"title-of-a-story","class":"c-title"})
# songs = soup.select_one('div.pmc-paywall h3#title-of-a-story.c-title')
songs = soup.select('li ul li h3')
songs = [song.getText().strip() for song in songs]
pprint.pprint(songs)