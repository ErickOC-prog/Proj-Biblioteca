from database import conectar


def cadastro_livro():
        conexao=conectar()
        cursor=conexao.cursor()
        cursor.execute("""
            INSERT INTO livros"""
        )





def listar_livros():
    print("n")

