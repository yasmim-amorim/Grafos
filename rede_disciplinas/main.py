# main.py
# ==========================================
# Menu: Rede de Disciplinas e Pré-requisitos
# ==========================================

from grafo_disciplinas import GrafoDisciplinas

def menu():
    print("\n🎓 REDE DE DISCIPLINAS E PRÉ-REQUISITOS")
    print("1. Adicionar disciplina")
    print("2. Remover disciplina")
    print("3. Adicionar pré-requisito")
    print("4. Remover pré-requisito")
    print("5. Consultar pré-requisitos")
    print("6. Verificar dependência entre duas disciplinas")
    print("7. Verificar se há ciclos")
    print("8. Gerar ordem das disciplinas (ordenação topológica)")
    print("0. Sair")

def main():
    g = GrafoDisciplinas()

    # Exemplo de disciplinas iniciais
    g.adicionar_disciplina("Algoritmos")
    g.adicionar_disciplina("Estrutura de Dados")
    g.adicionar_disciplina("Banco de Dados")
    g.adicionar_disciplina("Redes de Computadores")

    # Adicionando pré-requisitos
    g.adicionar_prerequisito("Estrutura de Dados", "Algoritmos")
    g.adicionar_prerequisito("Banco de Dados", "Estrutura de Dados")
    g.adicionar_prerequisito("Redes de Computadores", "Estrutura de Dados")

    while True:
        menu()
        opc = input("Escolha uma opção: ")

        if opc == "1":
            nome = input("Nome da disciplina: ").title()
            g.adicionar_disciplina(nome)

        elif opc == "2":
            nome = input("Disciplina a remover: ").title()
            g.remover_disciplina(nome)

        elif opc == "3":
            m = input("Disciplina: ").title()
            p = input("Pré-requisito: ").title()
            g.adicionar_prerequisito(m, p)

        elif opc == "4":
            m = input("Disciplina: ").title()
            p = input("Pré-requisito a remover: ").title()
            g.remover_prerequisito(m, p)

        elif opc == "5":
            m = input("Disciplina: ").title()
            g.consultar_prerequisitos(m)

        elif opc == "6":
            d1 = input("Disciplina 1: ").title()
            d2 = input("Disciplina 2: ").title()
            g.existe_dependencia(d1, d2)

        elif opc == "7":
            g.verificar_ciclo()

        elif opc == "8":
            g.ordem_topologica()

        elif opc == "0":
            print("Encerrando o programa... Até logo!")
            break

        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    main()