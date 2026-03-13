from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from assertpy import assert_that
from secrets import choice

#ARRANGE
driver = Chrome()

driver.get('https://www.saucedemo.com')

#ACT
driver.find_element(By.ID, 'user-name').send_keys('standard_user')
driver.find_element(By.NAME, 'password').send_keys('secret_sauce')
driver.find_element(By.XPATH, '//input[@class="submit-button btn_action"]').click()


#ASSERT
assert_that(driver.current_url).contains('inventory.html')

produtos = driver.find_elements(By.CLASS_NAME, 'inventory_item')
produto = choice(produtos) 

nome_produto = produto.find_element(By.CLASS_NAME, 'inventory_item_name ').text

botao_adicionar = produto.find_element(By.TAG_NAME, 'button')
botao_adicionar.click()

driver.find_element(By.CLASS_NAME, 'shopping_cart_link').click()
assert_that(driver.find_element(By.CLASS_NAME,'inventory_item_name').text).is_equal_to(nome_produto)
