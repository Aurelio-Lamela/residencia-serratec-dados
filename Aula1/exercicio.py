try:
    temperatura = int(input("Digite um valor:"))
    if temperatura  < -50:
        raise Exception("Valores menores que -50 não são permitidos!")

    elif temperatura > 60:
        raise Exception("Valores acima de 60 não são permitidos!")

    else:
        print("Temperatura válida!")

except ValueError:
    print("Digite somente numeros inteiros!")

except Exception as erro:
    print(erro)    




        

    
    
