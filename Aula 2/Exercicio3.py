print("\n Exercicio 3 \n")

valor_emprestimo = float(input("digtite o valor desejado: "))
salario = float(input("Digite seu salario: "))
numero_parcelas = int(input("digite a quantidade desejada de parcelas:"))

parcelas_emprestimo = valor_emprestimo/numero_parcelas

if parcelas_emprestimo <= (30/100)*salario:  # parcela de até 30% do salário
    print(f"Empréstimo aprovado, o valor das parcelas é: R$ {parcelas_emprestimo:.2f}")
else:
    print("emprestimo Recusado")

