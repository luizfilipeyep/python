# 4. Antecessor e sucessor
# Peça um número inteiro e mostre seu antecessor e sucessor.

numInput = int(input("Digite um número inteiro: "))
numResult = [numInput - 1, numInput + 1]
print(f"O número {numInput} tem como antecessor: {numResult[0]} e sucessor: {numResult[1]}")