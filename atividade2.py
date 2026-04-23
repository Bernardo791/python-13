
numero = -1

while numero < 0:
    numero = int(input("Digite um numero positivo: "))
    if numero < 0:
        print("ERRO! O numero nao pode ser negativo.")

print(f"Numero : {numero}")