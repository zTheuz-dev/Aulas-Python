print("vamos calcular sua média das suas 3 notas")

N1 = float(input("Digite o primeiro numero:"))
N2 = float(input("Digite outro numero:"))
N3 = float(input("Digite outro numero:"))

media = (N1+N2+N3)/3

if media >= 6:
    print("aprovado, sua média ficou:", media)
else:
    print("reprovado  sua média ficou:", media)


