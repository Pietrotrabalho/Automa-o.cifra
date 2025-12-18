import time
import pyautogui

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configuração do navegador
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

wait = WebDriverWait(driver, 20)

# 1️⃣ Acessa o site
driver.get("https://www.cifraclub.com.br/")

# 2️⃣ Clica no campo de busca
campo_busca = wait.until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="_R_a8nb_"]'))
)
campo_busca.click()
time.sleep(1)

# 3️⃣ Digita o nome da música
campo_busca.send_keys("Me leva colo de Deus")
time.sleep(1)

# 4️⃣ Enter com PyAutoGUI
pyautogui.press("enter")
time.sleep(3)

# 5️⃣ Clica na primeira cifra
primeira_cifra = wait.until(
    EC.element_to_be_clickable((
        By.XPATH,
        '//*[@id="body"]/div[2]/div[7]/ul/li[1]/a/div/div/div/p'
    ))
)
primeira_cifra.click()
time.sleep(3)

# 6️⃣ Aperta seta para baixo 2 vezes
pyautogui.press("down", presses=4, interval=0.5)
time.sleep(1)

# 7️⃣ Clica em "Baixar cifra"
botao_baixar = wait.until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="js-sg-dwl"]/span'))
)
botao_baixar.click()

time.sleep(5)

print("✅ Automação finalizada com sucesso!")
driver.quit()