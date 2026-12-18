print("====== CALCULADORA ======")
print("1 - Somar")
print("2 - Subtrair")
print("3 - Multiplicar")
print("4 - Dividir")
print("0 - Sair")

opcao = input("Escolha uma opcao: ")

if opcao == "0":
    print("Calculadora encerrada.")
elif opcao == "1" or opcao == "2" or opcao == "3" or opcao == "4":
    a = float(input("Digite o primeiro numero: "))
    b = float(input("Digite o segundo numero: "))

    if opcao == "1":
        resultado = a + b
        print("Resultado:", resultado)
    elif opcao == "2":
        resultado = a - b
        print("Resultado:", resultado)
    elif opcao == "3":
        resultado = a * b
        print("Resultado:", resultado)
    elif opcao == "4":
        if b == 0:
            print("Nao existe divisao por zero.")
        else:
            resultado = a / b
            print("Resultado:", resultado)
else:
    print("Opcao invalida.")
