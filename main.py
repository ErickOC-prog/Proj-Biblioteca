from livros import cadastro_livro, listar_livros, pesquisa
from menu_adm import menu_adm
from login import login

user=input("Login:").lower
senha=input("Senha:")

login( user, senha)


def menu_normal():
 
    while True:
        print("-----MENU-----")
        resposta=input("Escolha uma opção:\nLivros\nUsuarios\nEncerrar\nEscolha:").lower()

        if resposta=="adm":
            menu_adm()

        elif resposta=="livros":
            resposta_menu_livro=input("Escolha uma opção:\nCadastrar\nListar livros\nPesquisa\nExcluir livro\nOpção:").lower()

            if resposta_menu_livro=="cadastrar":
                nome=input("Nome do livro:").title()
                autor=input("Autor do livro:").title()
                ano=input(int("Ano do livro:"))
                genero=input("Gênero do livro:").title()
                faixa_etaria=input(int("Idade:"))

                cadastro_livro(nome, autor, ano, genero, faixa_etaria)

            if resposta_menu_livro=="listar":
                listar_livros()

            if resposta_menu_livro=="pesquisa":
                print("----Pesquisa----")
                pergunta_pesquisa=input("Escreva o nome do livro que deseja:\n")

                pesquisa(pergunta_pesquisa)
