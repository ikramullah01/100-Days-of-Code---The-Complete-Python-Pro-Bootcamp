from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_options)


driver.get("https://www.linkedin.com/feed/")

username = driver.find_element(By.ID,value="username")
username.send_keys("ikram@gmail.com")

password = driver.find_element(By.ID,value="password")
password.send_keys("thisispassword")

submit_btn = driver.find_element(By.CSS_SELECTOR,value=".login__form_action_container button")
submit_btn.click()

text = input("test")
print(text)

pin = driver.find_element(By.CLASS_NAME,value="input__email_verification_pin")
pin.send_keys("123213")

# driver.get("https://secure-retreat-92358.herokuapp.com/")
# driver.get("https://en.wikipedia.org/wiki/Main_Page")
# driver.get("https://www.python.org/")
# event_times = driver.find_elements(By.CSS_SELECTOR, value=".event-widget time")
# event_names = driver.find_elements(By.CSS_SELECTOR, value=".event-widget li a")
# events_dict = {}
#
# for n in range(len(event_names)):
#     events_dict[n] = {
#         "time": event_times[n].text,
#         "name": event_names[n].text
#     }

# articlecount = driver.find_element(By.CSS_SELECTOR,value="#articlecount a")
# articlecount.click()

# portals = driver.find_element(By.LINK_TEXT,value="Content portals")
# portals.click()

# search = driver.find_element(By.NAME,value="search")
# search.send_keys("Python")
# search.send_keys(Keys.ENTER)
# # search.submit()
# print(search.get_attribute("class"))

# driver.quit()
#
# first_name = driver.find_element(By.NAME,value="fName")
# first_name.send_keys("ikram")
#
# last_name = driver.find_element(By.NAME,value="lName")
# last_name.send_keys("ullah")
#
# email = driver.find_element(By.NAME,value="email")
# email.send_keys("test@test.com")
#
# button = driver.find_element(By.CLASS_NAME,value="btn-primary")
# button.click()