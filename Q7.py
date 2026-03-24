def verificar_divisibilidade(numero):
    if numero % 2 == 0 and numero % 3 == 0:
        return True
    else:
        return False


def main():
    try:
        
        numero = int(input("Digite um número inteiro: "))
        if verificar_divisibilidade(numero):
            print(f"O número {numero} é divisível por 2 e por 3.")
        else:
            print(f"O número {numero} não é divisível por 2 e por 3.")
    except ValueError:
        print("Por favor, insira um número inteiro válido.")

if __name__ == "__main__":
    main()