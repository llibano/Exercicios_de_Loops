venda = [250, 330, 440, 540, 350, 250, 368, 40, 250, 30, 30]
vendedores = ['maria', 'mara', 'joão', 'silva', 'santos', 'mario', 'carlos', 'marly', 'xuxa', 'chica', 'zinha']
meta = 50 

i = 0 # criei um contador começando do zero 

while i < len(venda): # loop vai continuar enquanto i for menor que o tamanho da lista 
    if venda[i] >= meta: # verifica se a venda i é maior ou igual a meta 
        print(vendedores[i])
# se bater a meta imprime o nome do vendedor na mesma posicao i 
    i += 1