#Para criar arquivos
with open('blablacar.txt', 'w') as arquivo:
    arquivo.write('carros bonitos\n')
    arquivo.write('carros feios\n')
#------------------------------------------------------

#Para ler os Arquivos
with open('blablacar.txt', 'r') as arquivo:
    conteudo = arquivo.readline(),arquivo.readline()
print('Conteúdo do arquivo:')
print(conteudo)
#-----------------------------------------------------

#Para ler apenas uma linha do arquivo
arquivo.readline()
#-----------------------------------------------------

#Para fazer o Python ler desde o começo caso de erro
arquivo.seek(0)
#-----------------------------------------------------

#Para fechar o arquivo
arquivo.close()
#-----------------------------------------------------

#Parabéns, você terminou a aula de Arquivos :)
