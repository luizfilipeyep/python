# contador = 10
#
# while (contador >= 1):
#         print(f"Contagem atual: {contador}")
#         contador -= 1

# senha = "calabreso123"
# tentativa_senha = ""
# while senha != tentativa_senha:
#     tentativa_senha = input("Digite a senha: ")
#     if tentativa_senha != senha:
#         print("Senha incorreta, tente novamente")
#     else:
#         print("Senha correta!")

# compras = ["Arroz", "Feijão", "Leite", "Pão"]
#
# for item in compras:
#     print(item)

numeros = [5, 6, 2, 9, 0, 8, 2, 1, 5, 6]
for numero in numeros:
    if (numero % 2 == 0):
        break
    print(numero)