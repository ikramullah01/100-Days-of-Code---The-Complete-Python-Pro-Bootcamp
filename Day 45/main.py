from bs4 import BeautifulSoup
import requests
import re


response = requests.get("https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")
response.encoding = 'utf-8'
soup = BeautifulSoup(response.text,"html.parser")

movies_list = soup.find_all(name="h3",class_="title")
movie_names = []
movie_ranks = []
for movie in movies_list:
    movie_names.append(re.split(r'[):]', movie.getText())[1].strip())
    movie_ranks.append(int(re.split(r'[):]', movie.getText())[0]))


movie_ranks.reverse()
movie_names.reverse()
# print(movie_names)
with open("movies.txt","w") as file:
    for rank in movie_ranks:
        file.write(f"{rank}) {movie_names[rank-1]} \n")
print(movie_ranks)
print(movie_names)






















# response = requests.get("https://finehh.com")
# soup = BeautifulSoup(response.text,"html.parser")
# print(soup.prettify())
#
# articles = soup.select(selector="td.title span.titleline")
# article_texts = []
# article_links = []
#
# for article_tag in articles:
#     ar = article_tag.find(name="a")
#     article_texts.append(ar.getText())
#     article_links.append(ar.get('href'))
#
#
#
# article_upvotes = [int(score.getText().split(" ")[0]) for score in soup.find_all(name="span",class_="score")]
#
# highest_vote_index = article_upvotes.index(max(article_upvotes))
# print(article_links[highest_vote_index])
# print(article_texts[highest_vote_index])
# print(article_upvotes[highest_vote_index])




















# with open("website.html") as file:
#     contents = file.read()
#
# soup = BeautifulSoup(contents,"html.parser")
# all_a_tags = soup.find_all(name="a")
# print(all_a_tags)
#
# for tag in all_a_tags:
#     print(tag.attrs["href"])
#
# heading = soup.find(name="h1",id="name")
# print(soup.select_one(selector="ul li"))