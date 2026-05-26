numeros = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]


soma_total = 0

print("--- Números da lista ---")


for sublista in numeros:
    
    
    for numero in sublista:
        
        
        print(numero)
        
        
        soma_total += numero


print("\n--- Resultado ---")
print(f"A soma total de todos os números é: {soma_total}")