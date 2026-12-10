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

    print("Listando livros.....")

    conexao=conectar()
    cursor=conexao.cursor()
    
    cursor.execute("""SELECT * FROM livros""")

    livros=cursor.fetchall

    for livro in livros:
          print(livro)

    cursor.close()
    conexao.close()

def pesquisa(pergunta_pesquisa):
      conexao=conectar()
      cursor=conexao.cursor()

      cursor.execute("""
        SELECT * FROM livros
        WHERE nome=%s""",(pergunta_pesquisa,))

      livros=cursor.fetchall()

      print("----Resultados----")
      print(livros)

      cursor.close()
      conexao.close()

      

