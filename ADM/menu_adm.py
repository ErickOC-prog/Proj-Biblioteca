from login import verificar_adm
from livros import cadastro_livro
from main import menu_normal
import time
def menu_adm():
    login=input("Login:")
    senha=input("Senha")

    if not verificar_adm(login, senha):
        print("Acesso negado!!!")
        return 

    while True:

        print("----Menu-ADM----")

        print("Opções:\nCadastrar livro\nExcluir livro\nProcurar usuario\nExcluir Usuario\nTornar-se usuario")

        resposta_menu=input("Opção:").lower()

        if resposta_menu=="cadastrar livro":
                            
            nome=input("Nome do livro:").title()
            autor=input("Autor do livro:").title()
            ano=input(int("Ano do livro:"))
            genero=input("Gênero do livro:").title()
            faixa_etaria=input(int("Idade:"))
            
            cadastro_livro(nome, autor, ano, genero, faixa_etaria)

        elif resposta_menu=="excluir livro":
            print("Não codado")

        elif resposta_menu=="procurar usuario":
            print("nao codado")

        elif resposta_menu=="tornar-se usuario":

            print("Abrindo menu de usuario........")

            time.sleep(1)

            print("Para se tornar adm novamente digite -adm- no menu principal de usuario")

            time.sleep(1.5)

            menu_normal()