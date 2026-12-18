nome = input("Qual é o seu nome? ")
idade = int(input("Qual é a sua idade? "))
ingresso = int(input("Quantos ingressos você vai comprar? "))

if idade < 18 or idade >= 65:
    print("50% de desconto no ingresso para menores de idade.")
    preco = 30 * ingresso * 0.5
    print("o valor total ficará: R$", preco) 

elif idade >=18: 
    print("o valor total ficará: R$", 30 * ingresso)

    