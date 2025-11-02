# main.py
# ==========================================
# Menu para Rede de Transporte Público
# ==========================================
from grafo_transporte import GrafoTransporte

def menu():
    print("\n🚇 REDE DE TRANSPORTE PÚBLICO (Ônibus/Metrô)")
    print("1. Adicionar estação")
    print("2. Adicionar conexão entre estações")
    print("3. Consultar rotas de uma estação")
    print("4. Verificar conexão direta")
    print("5. Calcular trajeto mais rápido (Dijkstra)")
    print("0. Sair")

def main():
    g = GrafoTransporte()

    # Algumas estações iniciais (exemplo)
    g.adicionar_estacao("Estação A")
    g.adicionar_estacao("Estação B")
    g.adicionar_estacao("Estação C")
    g.adicionar_estacao("Estação D")

    # Conexões iniciais (com tempo em minutos)
    g.adicionar_conexao("Estação A", "Estação B", 5)
    g.adicionar_conexao("Estação B", "Estação C", 8)
    g.adicionar_conexao("Estação A", "Estação C", 15)
    g.adicionar_conexao("Estação C", "Estação D", 7)

    while True:
        menu()
        opc = input("Escolha uma opção: ")

        if opc == "1":
            nome = input("Nome da estação: ").title()
            g.adicionar_estacao(nome)

        elif opc == "2":
            o = input("Origem: ").title()
            d = input("Destino: ").title()
            t = int(input("Tempo (min): "))
            g.adicionar_conexao(o, d, t)

        elif opc == "3":
            origem = input("Estação de origem: ").title()
            g.consultar_rotas(origem)

        elif opc == "4":
            o = input("Origem: ").title()
            d = input("Destino: ").title()
            g.verificar_conexao(o, d)

        elif opc == "5":
            inicio = input("Estação inicial: ").title()
            g.dijkstra(inicio)

        elif opc == "0":
            print("Encerrando o programa...")
            break

        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    main()