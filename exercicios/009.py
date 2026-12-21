# Exercício 9 — Calculadora com operações
# Dificuldade: iniciante/intermediário
#
# Agora vamos juntar vários conceitos que você já aprendeu.
#
# Crie uma calculadora que:
# 1. Solicite dois números ao usuário.
# 2. Pergunte qual operação deseja realizar.
# 3. Permita quatro operações:
#    - Adição (+)
#    - Subtração (-)
#    - Multiplicação (*)
#    - Divisão (/)
# 4. Exiba o resultado.
# Desafios adicionais:
# - Informe quando o usuário escolher uma operação inválida.
# - Impeça a divisão por zero.
# Dicas:
# - Utilize float() para receber os números.
# - Utilize input() para receber a operação.
# - Utilize if, elif e else para organizar as operações.

print("CALCULADORA")

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

print("1- SOMA (+)")
print("2- SUBTRAÇÃO (-)")
print("3- MULTIPLICAÇÃO (*)")
print("4- DIVISÃO (/)")

op = int(input("Digite o operador: "))

if (op == 1):
    sum = n1 + n2
    print(f"A SOMA entre {n1:.2f} e {n2:.2f} é igual a {sum:.2f}.")
elif (op == 2):
    sub = n1 - n2
    print(f"A SUBTRAÇÃO entre {n1:.2f} e {n2:.2f} é igual a {sub:.2f}.")
elif (op == 3):
    mult = n1 * n2
    print(f"A MULTIPLICAÇÃO entre {n1:.2f} e {n2:.2f} é igual a {mult:.2f}.")
elif (op == 4):
    if (n2 != 0):
        div = n1 / n2
        print(f"A DIVISÃO entre {n1:.2f} e {n2:.2f} é igual a {div:.2f}.")
    else:
        print("Não é possível dividir por ZERO.")
else:
    print("Opção invalida!")






