# configurações e abrindo o navegador com o perfil do usuário para acessar o WhatsApp Web
from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import urllib.parse
import time 
import os

options = webdriver.ChromeOptions()
options.add_argument(r"--user-data-dir=C:\Users\renan\AppData\Local\Google\Chrome\User Data\Profile Selenium")
driver = webdriver.Chrome(options=options)

tabela = pd.read_excel("Envios.xlsx")


driver.get("https://web.whatsapp.com/")
# esperar a página carregar e espera um elemento que só existe na tela carragada aparecer e clicar na caixa de mensagem
while len(driver.find_elements(By.ID, 'side')) <1:
    time.sleep(1)
time.sleep(2)    #garantir que a página carregou completamente para o usuário 
#whatsapp aberto

for linha in tabela.index:
    nome = tabela.loc[linha, "nome"]
    numero = tabela.loc[linha, "telefone"]
    mensagem = tabela.loc[linha, "mensagem"]
    


    texto = mensagem.replace("fulano", nome)
    texto = urllib.parse.quote(texto)

#enviar a mensagem
    link = f"https://web.whatsapp.com/send?phone={numero}&text={texto}"  

    driver.get(link)
    # esperar a página carregar e espera um elemento que só existe na tela carragada aparecer e clicar na caixa de mensagem
    while len(driver.find_elements(By.ID, 'side')) <1:
        time.sleep(1)
    time.sleep(2)    #garantir que a página carregou completamente para o usuário 

    driver.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[4]/div/span/button/div/div/div[1]/span').click()  # clicar na caixa de mensagem
    
    time.sleep(5)  # esperar a mensagem ser enviada



input("Press Enter after scanning the QR code")