from livros import cadastro_livros

while True:
    print("-----MENU-----")
    resposta=input("Escolha uma opção:\nLivros\nUsuarios\nEncerrar\nEscolha:").lower()

    if resposta=="livros":
        resposta_menu_livro=input("Escolha uma opção:\nCadastrar\nListar livros\nPesquisa\nExcluir livro\nOpção:").lower()
        if resposta_menu_livro=="cadastrar":
            nome=input("Nome do livro:").title()
            autor=input("Autor do livro:").title()
            ano=input(int("Ano do livro:"))
            genero=input("Gênero do livro:").title()
            faixa_etaria=input(int("Idade:"))

            cadastro_livros(nome, autor, ano, genero, faixa_etaria)

