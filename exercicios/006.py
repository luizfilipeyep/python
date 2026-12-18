# Exercício 6 — Positivo, negativo ou zero
# Crie um programa que:
# 1. Solicite um número ao usuário.
# 2. Verifique se ele é positivo, negativo ou igual a zero.
# 3. Exiba uma mensagem correspondente.
# Dicas:
# - Utilize if para verificar uma condição.
# - Utilize elif para verificar outra condição.
# - Utilize else para os demais casos.

num = float(input("Digite um número: "))

if (num > 0):
    print(f"O número {num} é POSITIVO.")
elif (num < 0):
    print(f"O número {num} é NEGATIVO.")
else:
    print(f"O número {num} é ZERO")
