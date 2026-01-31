# Leitura dos dois valores inteiros
#valor1 = int(input("Digite o primeiro valor inteiro: "))
#valor2 = int(input("Digite o segundo valor inteiro: "))

# Cálculo do produto
#PROD = valor1 * valor2

# Exibição do resultado
#print(f"PROD = {PROD}")


# Leitura do salário atual
salario = float(input("Digite o salário do funcionário: "))

# Determina o percentual de reajuste com base no salário
if salario <= 400.00:
    percentual = 15
elif salario <= 800.00:
    percentual = 12
elif salario <= 1200.00:
    percentual = 10
elif salario <= 2000.00:
    percentual = 7
else:
    percentual = 4

# Cálculo do reajuste e novo salário
reajuste = salario * percentual / 100
novo_salario = salario + reajuste

# Exibição dos resultados
print(f"Novo salário: R$ {novo_salario:.2f}")
print(f"Reajuste ganho: R$ {reajuste:.2f}")
print(f"Em percentual: {percentual} %")
