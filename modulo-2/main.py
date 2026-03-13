from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

driver = Chrome()

driver.get('https://demo.prestashop.com/#/en/front')

action = ActionChains(driver)

WebDriverWait(driver, 15).until(EC.frame_to_be_available_and_switch_to_it((By.ID, 'frameLive')))

WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'category > .dropdown-item[href*="clothes"]'))).click()

action.move_to_element(
    driver.find_element(By.CSS_SELECTOR, 'thumbnail-top')[0]
).perform()

import time ; time.sleep(5)
driver.find_element(By.CSS_SELECTOR, 'product-flags .new').is_displayed
driver.switsh_to.default_content()
import time ; time.sleep(2)
driver.find_element(By.CSS_SELECTOR, '[alt="Prestashop logo"]')