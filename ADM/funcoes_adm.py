from Banco_De_Dados.database import conectar
import time

def verificar_adm(login, senha):

    print("Verificando......")
    time.sleep(1)

    conexao=conectar()
    cursor=conexao.cursor()

    cursor.execute("""SELECT login, senha, tipo FROM contas""")

    dados=cursor.fetchall

    for dados in dados:
        if dados[2]=="adm":
            if dados[0]==login or "pessoa" and dados[1]==senha or 0000:
                print("----Verificado com sucesso----")
                time.sleep(1)
                print("Seja bem-vindo")

                return True

            else:
                print("Informações incorretas!!")
            
                return False
            
        else:

            print("Essa conta não é adm")

            return False

def criar_adm():

    print("--Criar conta ADM--")
    nome=input("Nome pessoal:")
    nome_user=input("Nome de usuario:")
    email=input("email:")
    idade=int(input("idade:"))
    funcao=input("Setor/funçao:")
    tipo="adm"

    senha=input("Senha:")
    confirmacao_senha=input("Confirme a senha:")

    if not senha==confirmacao_senha:
        print("Senha não é igual a senha confirmada!")

    conexao=conectar()
    cursor=conexao.cursor()

    cursor.execute("""
    INSERT INTO adms (nome, user, email, idade, funcao, tipo)
    VALUES (%s, %s, %s, %s, %s, %s)""",(nome, nome_user, email, idade, funcao, tipo))

    conexao.commit()
    cursor.close()
    conexao.close()