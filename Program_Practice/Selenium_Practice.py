from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


##### https://practice.expandtesting.com/ ######

options = webdriver.ChromeOptions()
# options.add_argument('--headless')
options.add_argument("--incognito")
driver = webdriver.Chrome(options=options)

# options.add_experimental_option('--headless', True)
# options.add_experimental_option('--incognito', True)
# driver = webdriver.Chrome()

# driver.get("https://practice.expandtesting.com/drag-and-drop-circles")
# driver.maximize_window()
# source1 = driver.find_element(By.XPATH, "//div[@class = 'red']")
# source2 = driver.find_element(By.XPATH, "//div[@class = 'green']")
# source3 = driver.find_element(By.XPATH, "//div[@class = 'blue']")
# source = [source1, source2, source3]
#
# target = driver.find_element(By.XPATH, "//div[@id= 'target']")

##### Action object ######
action = ActionChains(driver)

#### Explicit wait #####
wait = WebDriverWait(driver, 10)

# for circle in source:
#     action.drag_and_drop(circle, target).perform()

####### Mouse hover ######
# driver.get("https://practice.expandtesting.com/hovers")
#
# element1 = driver.find_element(By.XPATH, '//div[@data-testid="user-1"]')
# element2 = driver.find_element(By.XPATH, '//div[@data-testid="user-2"]')
# element3 = driver.find_element(By.XPATH, '//div[@data-testid="user-3"]')
# element = [element1, element2, element3]
# for ele in element:
#     action.move_to_element(ele).perform()

#### Right click

# driver.get("https://practice.expandtesting.com/context-menu")
# element = driver.find_element(By.XPATH, "//div[@id='hot-spot']")
# action.context_click(element).perform()

# driver.get("https://practice.expandtesting.com/notification-message-rendered")
#
# click_here = wait.until(EC.visibility_of_element_located((By.LINK_TEXT, "Click here")))
# click_here.click()
#
# expected1 = "Action successful"
# expected2 = "Action unsuccessful, please try again"
#
# message = wait.until(EC.visibility_of_element_located((By.XPATH,"//div[@id = 'flash']/child::b")))
#
# msg_text = message.text
# print(msg_text)
# # assert message.text == expected
# assert msg_text == expected2 or msg_text == expected1

##### Drop-Down #####

driver.get("https://practice.expandtesting.com/dropdown")

dropdown1 = wait.until(EC.visibility_of_element_located((By.XPATH, "//select[@id = 'dropdown']")))
ele = Select(dropdown1)
# ele.select_by_visible_text('Option 1')

options = ele.options

for option in options:
    print(option.text)


drop_down2= wait.until(EC.visibility_of_element_located((By.XPATH, "//select[@id = 'elementsPerPageSelect']")))
ele2 = Select(drop_down2)
options = ele2.options
for option in options:
    print(option.text)


drop_down3 = wait.until(EC.visibility_of_element_located((By.XPATH, "//select[@id='country']")))
ele3 = Select(drop_down3)
options = ele3.options
for option in options:
    print(option.text)
