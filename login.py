from Banco_De_Dados.database import conectar
from ADM.menu_adm import menu_adm
from main import menu_normal

def login(login, senha):
    print("Verificando conta....")

    conexao=conectar()
    cursor=conexao.cursor()

    cursor.execute("""SELECT username, senha, tipo FROM contas""")

    dados=cursor.fetchall()

    for dados in dados:

        if dados["username"]==login and dados["senha"]==senha:
            if dados["tipo"]=="adm":
                menu_adm()

            elif dados["tipo"]=="usuario":
                menu_normal

            else:
                print([ValueError])

        else: 
            print([ValueError])