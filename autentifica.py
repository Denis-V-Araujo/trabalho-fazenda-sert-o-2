import dados
from tabulate import tabulate

def cadastrarUsuario():
    print("\n===== CADASTRO DE USUARIO =====")
    nome  = input("Nome completo: ")
    login = input("Login: ")

    for u in dados.usuarios:
        if u["login"] == login:
            print("Login ja cadastrado. Escolha outro.")
            return

    senha = input("Senha: ")
    print("Perfil:  1 - ADM   2 - CLIENTE")
    perfil = input("Escolha: ")

    tipoPerfil = "ADM" if perfil == "1" else "CLIENTE"

    usuario = {
        "codigo":       len(dados.usuarios) + 1,
        "nome":         nome,
        "login":        login,
        "senha":        senha,
        "perfil":       tipoPerfil,
        "agendamentos": []
    }
    dados.usuarios.append(usuario)
    print(f"Usuario '{login}' cadastrado como {tipoPerfil} com sucesso!")


def listarUsuarios():
    print("\n===== USUARIOS CADASTRADOS =====")
    if not dados.usuarios:
        print("Nenhum usuario cadastrado.")
        return
    tabela = [[u["codigo"], u["nome"], u["login"], u["perfil"]] for u in dados.usuarios]
    print(tabulate(tabela, headers=["#", "Nome", "Login", "Perfil"], tablefmt="rounded_outline"))


def fazerLogin():
    print("\n===== LOGIN - FAZENDA SERTAO =====")
    if not dados.usuarios:
        print("Nenhum usuario cadastrado.")
        return

    login = input("Login: ")
    senha = input("Senha: ")

    for u in dados.usuarios:
        if u["login"] == login and u["senha"] == senha:
            dados.usuario_logado[0] = u
            print(f"\nBem-vindo(a), {u['nome']}! Perfil: {u['perfil']}")
            return

    print("Login ou senha incorretos.")


def fazerLogout():
    dados.usuario_logado[0] = None
    print("Logout realizado com sucesso.")