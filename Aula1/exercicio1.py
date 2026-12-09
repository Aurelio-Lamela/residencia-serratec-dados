# 2)Crie um programa em Python que permita cadastrar alguns produtos e suas respectivas quantidades em estoque.
# O programa deverá:
# Solicitar o nome dos produtos.
# Armazenar os nomes em uma lista chamada produtos.
# Solicitar a quantidade em estoque de cada produto.
# Armazenar as quantidades em uma lista chamada quantidades.
# Utilizar try e except para tratar entradas inválidas.
# Utilizar raise para gerar erros personalizados quando:
# A quantidade informada for negativa.
# A quantidade informada for maior que 1000.
# O nome do produto estiver vazio.
# Exibir todos os produtos e suas respectivas quantidades.
# Calcular e exibir o total de produtos em estoque.
# Para sair do programa perguntar ao usuário se deseja cadastrar um novo produto

produtos = []
quantidades = []
nome = ""
quantidade = 0

while True:
    try:
        nome = input("Digite o nome do produto: ").strip()
        if nome == "":
            raise Exception("O nome do produto não pode estar vazio!") 
        
        quantidade = int(input("Digite a quantidade em estoque: "))
        if quantidade < 0:
            raise Exception("A quantidade não pode ser negativa!")
        elif quantidade > 1000:
            raise Exception("A quantidade não pode ser maior que 1000!")
        quantidades.append(quantidade)
        produtos.append(nome)

    except ValueError:
        print("Digite somente números inteiros para a quantidade!")
    except Exception as erro:
        print(erro)
    continuar = input("Deseja cadastrar um novo produto? (s/n): ").strip().lower()
    if continuar == 'n':
        break
    elif continuar != 's':
        print("Opção inválida! Digite 's' para sim ou 'n' para não.")
    

for i in range(len(produtos)):
    print(f"Produto:{produtos[i]},Quantidade em estoque:{quantidades[i]}")
total = sum(quantidades)
print(f"Total de produtos em estoque: {total}")