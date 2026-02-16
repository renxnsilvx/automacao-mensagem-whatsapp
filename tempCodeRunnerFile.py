# configurações e abrindo o navegador com o perfil do usuário para acessar o WhatsApp Web
from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import urllib.parse

options = webdriver.ChromeOptions()
options.add_argument(r"--user-data-dir=C:\Users\renan\AppData\Local\Google\Chrome\User Data\Profile Selenium")
driver = webdriver.Chrome(options=options)

tabela = pd.read_excel("Envios.xlsx")

driver.get("https://web.whatsapp.com/")


#whatsapp aberto

for linha in tabela.index:
    nome = tabela.loc[linha, "nome"]
    numero = tabela.loc[linha, "telefone"]
    mensagem = tabela.loc[linha, "mensagem"]
    arquivo = tabela.loc[linha, "arquivo"]


#enviar a mensagem
texto = mensagem.replace("fulano", nome)
texto = urllib.parse.quote(texto)
link = f"https://web.whatsapp.com/send?phone={numero}&text={texto}"  


input("Press Enter after scanning the QR code")