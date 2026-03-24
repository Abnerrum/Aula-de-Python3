num = int(input("Digite um número: "))

if num % 2 == 0:
    print("Múltiplo de 2")

if num % 3 == 0:
    print("Múltiplo de 3")

if num % 5 == 0:
    print("Múltiplo de 5")

if num % 2 != 0 and num % 3 != 0 and num % 5 != 0:
    print("Nenhum dos anteriores")