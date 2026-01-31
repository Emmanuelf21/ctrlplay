# Solicita ao usuário um número inteiro positivo
n = int(input("Digite um número inteiro positivo: "))

# Inicializa a variável de soma
soma = 0

# Percorre de 1 até N
for i in range(1, n + 1):
    if i % 2 == 0:  # Verifica se o número é par
        soma += i

# Exibe o resultado
print(f"A soma dos números pares de 1 até {n} é: {soma}")
