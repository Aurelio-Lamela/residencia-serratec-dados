# O programa deverá:

# Exibir todos os livros cadastrados e suas informações.
# Permitir pesquisar um livro pelo título.
# Permitir cadastrar um novo livro.
# Permitir alterar o autor de um livro cadastrado.
# Permitir excluir um livro do dicionário.
# Exibir a quantidade total de livros cadastrados.

biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}
for titulo, info in biblioteca.items():
    print(f"Título: {titulo}, Autor: {info['autor']}, Ano: {info['ano']}, Status: {info['status']}")


#if titulo in biblioteca:
input_titulo = input("Digite o título do livro que deseja pesquisar:")
if input_titulo in biblioteca:
    #input_titulo = input("Digite o título do livro que deseja pesquisar: ")
    info = biblioteca[input_titulo]
    print(f"Titulo:{input_titulo},")
    print(f"Autor:{info['autor']},")
    print(f"Ano:{info['ano']},")
    
livro_novo = input("Digite o título do livro que deseja cadastrar:")

if livro_novo not in biblioteca:
    autor_novo = input("Digite o autor do livro:")
    ano_novo = int(input("Digite o ano de publicação do livro:"))
    status_novo = "Disponível"
    biblioteca[livro_novo] = {
        "autor": autor_novo,
        "ano": ano_novo,
        "status": status_novo
    }
    print(f"Livro '{livro_novo}' cadastrado com sucesso!")   


titulo_alterar = input("Digite o título do livro que deseja alterar o autor:")
if titulo_alterar in biblioteca:
    novo_autor = input("Digite o novo autor do livro:")
    biblioteca[titulo_alterar]["autor"] = novo_autor
    print(f"Autor do livro '{titulo_alterar}' alterado para '{novo_autor}' com sucesso!")

titulo_excluir = input("Digite o título do livro que deseja excluir:")
if titulo_excluir in biblioteca:
    del biblioteca[titulo_excluir]
    print(f"Livro '{titulo_excluir}' excluído com sucesso!")
else:
    print(f"Livro '{titulo_excluir}' não encontrado na biblioteca.")
    print(f"Livro '{titulo_excluir}' excluído com sucesso!") 
quantidade_livros = len(biblioteca)
print(f"Quantidade total de livros cadastrados: {quantidade_livros}")            