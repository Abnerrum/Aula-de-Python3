def verificar_multiplo(numero, divisor):
    if numero % divisor == 0:
        return True
    else:
        return False

# Testando a função
numero = 10
divisor = 5
if verificar_multiplo(numero, divisor):
    print(f"{numero} é múltiplo de {divisor}.")
else:
    print(f"{numero} não é múltiplo de {divisor}.")