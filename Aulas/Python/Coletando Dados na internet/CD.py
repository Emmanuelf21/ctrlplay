import requests as r
from bs4 import BeautifulSoup

try:
    resultado = r.get('https://www.uol.com.br')
except Exception as erro:
    print('Erro: ',erro)

else:
    resposta = resultado.text
    soup = BeautifulSoup(resposta, 'html.parser')

    #print(soup.title.string)

    #print(soup.p['class'])

    print(soup.find('h2',class_='kicker kicker--live headlineHorizontalLive__content__kicker').prettify())

url = 'https://www.uol.com.br/start/esport'
page = r.get(url)
#print(page.content)

soup = BeautifulSoup(page.content, 'html.parser')
#print(soup.prettify())

lista = ['lol','valorant','fifa','fortnite']

for paragrafo in soup.find_all('body'):
    for palavra in lista:
        for paragrafo_str in paragrafo.stripped_strings:
            if palavra.upper() in str(paragrafo_str).upper():
                print('NOTICIA SOBRE:', palavra.upper(), '\n', paragrafo_str,'\n')
                break