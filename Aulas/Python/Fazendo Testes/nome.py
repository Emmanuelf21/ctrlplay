#retorna um nome com os sobrenomes em nome de tamanho
def sobrenomenaordem(nome, sobrenome1, sobrenome2):
    if(len(sobrenome2)>len(sobrenome1)):
        return nome+' '+sobrenome1+' '+sobrenome2
    else:
        return nome+' '+sobrenome2+' '+sobrenome1
    
print(sobrenomenaordem('Jose','Dias','Saraiva'))
print(sobrenomenaordem('Joao','Madureira','Silva'))