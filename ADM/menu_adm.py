from login import verificar_adm

def menu_adm():
    login=input("Login:")
    senha=input("Senha")

    if not verificar_adm(login, senha):
        print("Acesso negado!!!")
        return 

    while True:

        print("----Menu-ADM----")

        print("")
