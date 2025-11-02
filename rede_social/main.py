# main.py
# ======================================
# Menu de interação com o grafo social
# ======================================

from grafo_social import RedeSocial

def menu():
    print("\n👥 REDE SOCIAL DE USUÁRIOS")
    print("1. Adicionar usuário")
    print("2. Remover usuário")
    print("3. Adicionar amizade")
    print("4. Remover amizade")
    print("5. Listar amigos de um usuário")
    print("6. Verificar se dois usuários são amigos")
    print("7. Sugerir novos amigos")
    print("8. Ver grau de influência (quantos amigos tem)")
    print("0. Sair")

def main():
    rede = RedeSocial()

    # Usuários iniciais
    rede.adicionar_usuario("Ana")
    rede.adicionar_usuario("Bruno")
    rede.adicionar_usuario("Carlos")
    rede.adicionar_usuario("Diana")

    # Amizades iniciais
    rede.adicionar_amizade("Ana", "Bruno")
    rede.adicionar_amizade("Bruno", "Carlos")

    while True:
        menu()
        opc = input("Escolha uma opção: ")

        if opc == "1":
            nome = input("Nome do usuário: ").title()
            rede.adicionar_usuario(nome)

        elif opc == "2":
            nome = input("Usuário a remover: ").title()
            rede.remover_usuario(nome)

        elif opc == "3":
            n1 = input("Usuário 1: ").title()
            n2 = input("Usuário 2: ").title()
            rede.adicionar_amizade(n1, n2)

        elif opc == "4":
            n1 = input("Usuário 1: ").title()
            n2 = input("Usuário 2: ").title()
            rede.remover_amizade(n1, n2)

        elif opc == "5":
            nome = input("Usuário: ").title()
            rede.listar_amigos(nome)

        elif opc == "6":
            n1 = input("Usuário 1: ").title()
            n2 = input("Usuário 2: ").title()
            rede.verificar_conexao(n1, n2)

        elif opc == "7":
            nome = input("Usuário: ").title()
            rede.sugerir_amigos(nome)

        elif opc == "8":
            nome = input("Usuário: ").title()
            rede.grau_influencia(nome)

        elif opc == "0":
            print("Saindo da rede social... Até logo!")
            break

        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()