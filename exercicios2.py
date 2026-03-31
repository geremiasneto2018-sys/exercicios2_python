soma = 0

while True:
    numero = int(input("Digite um numero (0 para parar): "))

    if numero == 0:
        break
    soma+= numero

print("soma total:", soma)