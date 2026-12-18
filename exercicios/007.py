# Exercício 7 — Verificador de maioridade
# Objetivo: praticar estruturas condicionais com números inteiros.
#
# Crie um programa que:
# 1. Solicite a idade do usuário.
# 2. Verifique se ele tem 18 anos ou mais.
# 3. Caso tenha, informe que é maior de idade.
# 4. Caso contrário, informe que é menor de idade.
# Desafio adicional:
#
# Impeça que o programa aceite idades negativas.

age = int(input("Digite sua idade: "))

if (age < 0):
    print("Idade não aceita.")
elif (age >= 18):
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")