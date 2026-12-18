nota1 = float(input("Digite Sua nota do Primeiro trimestre "));
nota2 = float(input("Digite Sua nota do Segundos Trimestre "));
nota3 = float(input("Digite Sua nota do Terceiro trimestre" ));
soma = nota1 + nota2 + nota3

print(soma)

if soma >= 60:
    print("você passou de ano.");
elif soma >= 40:
    print("você está de recuperação.");
else:
    print("você foi reprovado.");

    



