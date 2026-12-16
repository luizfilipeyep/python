frutas = ["Banana", "Maçã", "Uva"]
print(frutas)
print(frutas[2])
frutas[2] = "Abacaxi"
print(frutas[2])
frutas.append("Morango")
print(frutas)
frutas.insert(1, "Kiwi")
print(frutas)
frutas.remove("Banana")
print(frutas)

if ("Maçã" in frutas):
    print("Tem Maçã nas frutas")

#dicionarios
dados = {"nome":"Luiz", "idade":22}
print(f"Seu nome é {dados['nome']} e sua idade é {dados['idade']} anos")

dados["idade"] += 1
print(f"Seu nome é {dados['nome']} e sua idade é {dados['idade']} anos")
