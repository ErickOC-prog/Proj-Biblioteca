from database import conectar


def cadastro_livro(nome, autor, ano, genero, faixa_etaria):
        conexao=conectar()
        cursor=conexao.cursor()
        cursor.execute("""
            INSERT INTO livros (nome, autor, ano, genero, faixa_etaria)
            VALUES (%s, %s, %s, %s, %s)
            """, (nome, autor, ano, genero, faixa_etaria)
        )

        conexao.commit()

        cursor.close()
        conexao.close()     





def listar_livros():
    print("n")

