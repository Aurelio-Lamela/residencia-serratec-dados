try:
    idade = int(input("Digite sua idade: "))

    if idade < 0:
        print("Idade negativa!")
    elif idade > 130:
        print("Idade acima do permitido!")
    else:
        print("Idade válida!")

except ValueError:
    print("Digite uma idade válida!")
