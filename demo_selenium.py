from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 
driver=webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
#driver.forward()
#driver.back()
#driver.refresh()
#finding elements
element=driver.find_element(By.PARTIAL_LINK_TEXT,"Udemy Courses").click()
driver.save_screenshot("after_home_click.png")
wait=WebDriverWait(driver,10)
element = wait.until(EC.presence_of_element_located((By.PARTIAL_LINK_TEXT,"Udemy Courses")))
driver.back()
driver.forward()
print("selenium assgignment done")








