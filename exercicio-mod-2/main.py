from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = Chrome()

driver.get('https://shop.qaautomationlabs.com/index.php')

input_email = driver.find_element(By.ID, 'email')
input_email.clear()
input_email.send_keys("demo@demo.com")

input_password = driver.find_element(By.ID, 'password') 
input_password.clear()
input_password.send_keys("demo")

login_Btn = driver.find_element(By.ID, 'loginBtn') 
login_Btn.click()

link_shop_now = driver.find_element(By.LINK_TEXT, "Shop Now")
link_shop_now.click()

#botao_add = driver.find_element(By.CSS_SELECTOR, "button.addToCart[data-id='25']")
#botao_add.click()

produto_blue_pant = driver.find_element(
    By.CSS_SELECTOR,
    "a[href='product.php?id=25']"
)
produto_blue_pant.click()

texto_titulo_pdp = driver.find_element(
    By.XPATH,
    "//h3[normalize-space()='Blue Pant']"
).text
#print(titulo_pdp)

botao_comprar = driver.find_element(
    By.CSS_SELECTOR,
    "button.addToCart[data-id='25']"
)
botao_comprar.click()

botao_cart= driver.find_element(By.ID, 'cartdesk')
botao_cart.click()



texto_produto_nome_cart = driver.find_element(
    By.XPATH,
    "//td[contains(@class, 'align-left') and normalize-space()='Blue Pant']"
).text

print(texto_titulo_pdp)

print(texto_produto_nome_cart)



resultado = (texto_titulo_pdp == texto_produto_nome_cart)
print(resultado)