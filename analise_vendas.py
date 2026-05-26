meta = 10000
vendas = [
    ['joão', 15000],
    ['julia',27000],
    ['marcus', 9900],
    ['maria', 3750],
    ['Ana', 10300],
    ['Alon0', 7870],
]

print(" vendedores que bateram a meta ")

for vendedor in vendas:
    nome = vendedor[0]
    valor_vendido = vendedor[1]

    if valor_vendido >= meta:

        print(f"o vendedor {nome} bateu a meta com R$ {valor_vendido} em vendas.")


