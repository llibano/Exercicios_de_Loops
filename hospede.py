quantidade_pessoas = int(input("quantas pessoas vão  ficar no quarto ?"))

quarto = []

for i in range(quantidade_pessoas):
    print(f"\n cadastro do hospede {i + 1}")

    nome = input("Digite o nome do hospede : ")
    cpf = input("Digite o cpf do hospede :")

    hospede = [nome, f" cpf:{cpf}"]

    quarto.append(hospede)

print("\n ----- Resultado do Quarto ------")
print(quarto)