import autentifica
import sistema
import dados

while True:
    print("""
===== SISTEMA FAZENDA SERTÃO =====
1 - Login
2 - Cadastrar Usuário
0 - Sair
""")

    op = input("Opção: ")

    if op == "1":
        autentifica.fazerLogin()

        if dados.usuario_logado[0]:
            if dados.usuario_logado[0]["perfil"] == "ADM":
                sistema.menuAdm()
            else:
                sistema.menuCliente()

    elif op == "2":
        autentifica.cadastrarUsuario()

    elif op == "0":
        break

    else:
        print("Opção inválida.")