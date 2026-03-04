from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

url = "https://www.imdb.com/search/title/?release_date=2024-01-01,2024-12-31"
driver.get(url)

time.sleep(5)

movies = []
storylines = []

movie_blocks = driver.find_elements(By.CLASS_NAME, "lister-item-content")

for movie in movie_blocks:
    try:
        title = movie.find_element(By.TAG_NAME, "h3").text
    except:
        title = "No Title"

    try:
        storyline = movie.find_elements(By.TAG_NAME, "p")[1].text
    except:
        storyline = "No Storyline"

    movies.append(title)
    storylines.append(storyline)

driver.quit()

data = pd.DataFrame({
    "Movie Name": movies,
    "Storyline": storylines
})

data.to_csv("../data/movies_2024.csv", index=False)

print("Dataset saved successfully!")