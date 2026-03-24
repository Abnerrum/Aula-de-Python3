def verificar_multiplo_de_3(numero):
    if numero % 3 == 0:
        return True
    else:
        return False

# Testando a função
numero = int(input("Digite um número: "))
if verificar_multiplo_de_3(numero):
    print(f"{numero} é múltiplo de 3.")
else:
    print(f"{numero} não é múltiplo de 3.")