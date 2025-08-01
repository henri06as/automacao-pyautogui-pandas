

import pyautogui
import time

pyautogui.PAUSE = 0.2

# abrir o navegador 
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
time.sleep(2)
pyautogui.click(x=302, y=643)
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(3)   


pyautogui.click(x=498, y=377)

pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab") 
pyautogui.write("sua senha")
pyautogui.click(x=671, y=531) 
time.sleep(2)


import pandas as pd
import pyautogui
import time

pyautogui.PAUSE = 0.2


tabela = pd.read_csv("produtos.csv", sep=";")
tabela.columns = tabela.columns.str.strip().str.lower()


for i, linha in tabela.iterrows():
    pyautogui.click(x=441, y=256) 
    time.sleep(1)

    pyautogui.write(str(linha["codigo"]))
    pyautogui.press("tab")

    pyautogui.write(str(linha["marca"]))    
    pyautogui.press("tab")

    pyautogui.write(str(linha["tipo"]))
    pyautogui.press("tab")

    pyautogui.write(str(linha["categoria"]))
    pyautogui.press("tab")

    pyautogui.write(str(linha["preco_unitario"]))
    pyautogui.press("tab")

    pyautogui.write(str(linha["custo"]))
    pyautogui.press("tab")

    if not pd.isna(linha["obs"]):
        pyautogui.write(str(linha["obs"]))
    pyautogui.press("tab")
    pyautogui.doubleClick(x=594, y=570)
    pyautogui.press("enter")
    time.sleep(1)
    pyautogui.scroll(5000)
