from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from ollama import chat
from ollama import ChatResponse


models = ['mistral:7b', 'llama3.1:8b', 'qwen2.5:0.5b', 'gemma4:e4b']
texts = []
prompts = []

response: ChatResponse = chat(model='gemma3', messages=[
  {
    'role': 'user',
    'content': 'Why is the sky blue?',
  },
])

cefr_conversion = {'A1': 1, 'A2': 2, 'B1': 3, 'B2': 4, 'C1': 5, 'C2': 6}

driver = webdriver.Chrome()

driver.get("https://www.english.com/gse/teacher-toolkit/user/textanalyzer")

title = driver.title

driver.implicitly_wait(0.5)

text = response.message.content
cookies = driver.find_element(by = By.ID, value = "onetrust-accept-btn-handler")
cookies.click()

driver.implicitly_wait(2)

title_box = driver.find_element(by = By.NAME, value="title")
title_box.clear()
title_box.send_keys("Title")

text_box = driver.find_element(by = By.ID, value="requestdetails")
text_box.clear()
text_box.send_keys(text)

submit_button = driver.find_element(by = By.ID, value="analyzeText")
submit_button.click()

driver.implicitly_wait(2)

stats = driver.find_elements(by = By.XPATH, value="//ul[@class='textReports']/li/div/span[@class='ng-binding']")

cefr_level = stats[1].text

cefr_numerical = cefr_conversion[cefr_level]

driver.quit()