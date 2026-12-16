print("Olá, Mundo!")
nome = input(">>> Digite seu nome para começar: ")

print(f"Olá {nome}, seja bem-vindo! 😊")

idade = input(">>> Digite sua idade: ")
if (int(idade) < 18):
    print("Você não pode se cadastrar!🚫")
else:
    print("Vamos continuar!")