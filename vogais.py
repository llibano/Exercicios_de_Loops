palavra = input("digite uma palavra:").lower()

vogais = "aeiou"
quantidade_vogais = 0
i = 0

while i < len(palavra):

    if palavra[i] in vogais:
        quantidade_vogais += 1

    i += 1 

print(f"a palavra contem {quantidade_vogais} vogais)")