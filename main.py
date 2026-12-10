from livros import listar_livros, pesquisa
from ADM.menu_adm import verificar_adm
from login import login

user=input("Login:").lower
senha=input("Senha:")

login( user, senha)


def menu_normal():
 
    while True:
        print("-----MENU-----")
        resposta=input("Escolha uma opção:\nLivros\nUsuarios\nEncerrar\nEscolha:").lower()

        if resposta=="adm":

            verificar_adm()

        elif resposta=="livros":
            resposta_menu_livro=input("Escolha uma opção:\nListar livros\nPesquisa\nOpção:").lower()


            if resposta_menu_livro=="listar":
                listar_livros()

            elif resposta_menu_livro=="pesquisa":
                print("----Pesquisa----")
                pergunta_pesquisa=input("Escreva o nome do livro que deseja:\n")

                pesquisa(pergunta_pesquisa)
