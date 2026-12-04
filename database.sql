import psycopg

def conectar():
    conexao = psycopg.connect(
        host="localhost",
        dbname="proj_biblioteca",
        user="postgres",
        password="ifsc",
        port=5432
    )
    print("Conecta ao postgreSQL")
    return conexao

def criar_table()
    CREATE TABLE livros(
        id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    )