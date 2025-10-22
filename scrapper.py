from bs4 import BeautifulSoup
from urllib.request import urlopen
import csv
from selenium import webdriver
import time

driver = webdriver.Firefox()

# names of columns in .csv file 
field_names = ["series", "year", "mileage", "gearbox", "fuel_type", "price"]
num_of_columns = len(field_names)

series_count = 8 # this script scraps data about  bmw cars series 1-8
max_page_count = 600 # maximum number of pages of search results that will be scrapped
wait_time = 8 # time given to a page to fully load

with open('bmw_data3.csv', 'w', newline='', encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(field_names)

    for series in range(1, 1+series_count):

        driver.get(f"https://www.otomoto.pl/osobowe/bmw/seria-{series}")
        time.sleep(wait_time)  
        soup = BeautifulSoup(driver.page_source, features='html.parser')
        
        page_count = int(soup.find(attrs={"data-testid": "pagination-list"}).findAll("li")[-2].text)

        for i in range(min(page_count, max_page_count)):
            if(not soup):
                driver.get(f"https://www.otomoto.pl/osobowe/bmw/seria-{series}?page={i}")
                time.sleep(wait_time) 

                soup = BeautifulSoup(driver.page_source, features='html.parser')

            articles = soup.find_all("article", class_="ooa-yca59n e1i3khom0") # each article of this class describes one car

            for article in articles:
            
                car_info = [''] * num_of_columns
                car_info[0] = str(series)
                # attribute "data-parameter" has values like "year", "mileage", "gearbox" and "fuel_type"
                for i in range(1,5): 
                    obj = article.find(attrs={"data-parameter": field_names[i]})
                    if(obj): car_info[i] = obj.text
                # extract price value
                obj = article.find(class_="e1i3khom16 ooa-1n2paoq er34gjf0")
                if(obj):
                    car_info[-1] = obj.text
                
                if(''.join(car_info)):
                    writer.writerow(car_info)

            soup = None
            
        