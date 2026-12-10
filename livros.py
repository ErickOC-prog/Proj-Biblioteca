from Banco_De_Dados.database import conectar
import time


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

def excluir_livro():
      
      print("----Exclusão de livro----")

      conexao=conectar()
      cursor=conexao.cursor()

      cursor.execute("""SELECT livros.titulo,
                        unidades.id AS unidade_id
                        FROM livros
                        INNER JOIN unidades
                        ON livros.id=unidades.livro_id;
                     """)

      dados=cursor.fetchall()

      print(dados)

      livro=input("Escolha um livro:")

      for dados in dados:
            if {dados[0]} == livro:
                  print("Este livro está registrado!")

                  print(f"Livro:{dados[0]}, Unidades:{dados[1]}")

                  print("Unidades")

                  

            elif dados["nome"] != livro:
                  print("Livro não registrado!!")

            else:
                  print(ValueError)

            
