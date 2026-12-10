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

def criar_table(conexao):
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS livros(
        id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
        titulo VARCHAR(100) NOT NULL,
        autor VARCHAR(100) NOT NULL,
        ano INT,
        genero VARCHAR(100)
        idade INT NOT NULL
        )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS unidades(
        id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
        livro_id UUID NOT NULL,
        FOREIGN KEY (livro_id) REFERENCES livros(id)
        )""")
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contas(
        id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
        nome VARCHAR(100) NOT NULL,
        username VARCHAR(100) NOT NULL UNIQUE,
        email VARCHAR(100) NOT NULL UNIQUE,
        dt_nascimento DATE NOT NULL,
        senha TEXT NOT NULL
        tipo VARCHAR(10) NOT NULL
        )""")
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS emprestimos(
        id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
        conta_id UUID REFERENCES contas(id),
        unidade_id UUID REFERENCES unidades(id),
        data_emprestimo DATE NOT NULL,
        data_devolucao DATE
        )""")
    
    conexao.commit()
    cursor.close()
    
conexao = None

try:
    conexao = conectar()
    criar_table(conexao)

except Exception as erro:
    print(f"Falha na criação das tabelas: {erro}")

else:
    print("Tabelas criadas com sucesso!")

finally:
    if conexao:
        conexao.close()
        print("Conexão encerrada.")


