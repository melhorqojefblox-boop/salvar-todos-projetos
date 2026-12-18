numero = 1 
while numero <= 10000:
    print(numero)
    numero = numero + 1

    senha = ""

    while senha != "1234":
        senha = input("digite a senha: ")

    print("Acesso liberado")