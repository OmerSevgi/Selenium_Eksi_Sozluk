from selenium import webdriver
import time
from selenium.webdriver.common.by import By
import random

page_count=1
entries=[]
entry_count=1

driver = webdriver.Chrome()
url ="https://eksisozluk.com/formula-1--36306?p="

driver.get(url)
last_page=driver.find_element(By.CSS_SELECTOR, "a.last").text


while page_count<=10:
    page=random.randint(1,int(last_page))
    driver.get(url+str(page))
    elements=driver.find_elements(By.CSS_SELECTOR, "div.content")
    for element in elements:
        entries.append(element.text)
        time.sleep(2)
    page_count+=1
    
with open("eksi_f1_sozluk.txt", "w", encoding="utf-8") as file:
    for entry in entries:
        
        file.write(str(entry_count) + "\n " + entry + "\n\n")
        file.write("--------------------------------------------------\n")
        entry_count+=1
