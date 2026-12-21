# Exercício 8 — Par ou ímpar
# Agora vamos aprender um operador muito importante em Python: % (módulo).
#
# Sua missão:
#
# Crie um programa que:
# 1. Solicite um número inteiro.
# 2. Verifique se ele é par ou ímpar.
# 3. Apresente o resultado.
# 4. Identifique se o número digitado é zero.
# Dica:
#
# O operador % retorna o resto de uma divisão.
#
# Pense: o que acontece quando dividimos um número par por 2? E um número ímpar?

num = int(input("Digite um número: "))

if (num == 0):
    print("Número zero.")
elif (num % 2 == 0):
    print(f"O número {num} é PAR!")
else:
    print(f"O número {num} é ÍMPAR!")
