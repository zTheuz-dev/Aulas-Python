N1 = float(input("Digite o primeiro numero:"))
N2 = float(input("Digite outro numero:"))

soma = N1+N2

if soma >= 10:
    soma = soma + 5
else:
    soma = soma -7

print(f'o resultado é igual:{soma}')