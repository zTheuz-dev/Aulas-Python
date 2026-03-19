# Entrada de dados
nome = input("Digite o nome do candidato: ")
portugues = float(input("Nota de Português: "))
matematica = float(input("Nota de Matemática: "))
gerais = float(input("Nota de Conhecimentos Gerais: "))

media = (portugues + matematica + gerais) / 3

if media > 7 and portugues >= 5 and matematica >= 5 and gerais >= 5:
    situacao = "APROVADO"
else:
    situacao = "REPROVADO"

print("\n--- RESULTADO ---")
print(f"Nome: {nome}")
print(f"Português: {portugues}")
print(f"Matemática: {matematica}")
print(f"Conhecimentos Gerais: {gerais}")
print(f"Média: {media:.2f}")
print(f"Situação: {situacao}")
