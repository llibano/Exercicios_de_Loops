import random 

numero_secreto = random.randint(1, 100)
tentativas = 0
palpite = 0

print("Tente advinhar o numero de 1 a 100 !")

while palpite != numero_secreto:
    palpite = int(input("Qual é o numero ?"))

    tentativas += 1

    if palpite < numero_secreto:
        print("tente um numero maior! ")
    elif palpite >numero_secreto:
        print("tente um numero menor !")
print(f" parabéns ! você acertou o numero {numero_secreto} em {tentativas} tentativas")