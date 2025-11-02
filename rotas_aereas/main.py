# main.py
# ===================================
# Programa principal: menu interativo

from grafo import Grafo

def menu():
    print("\n✈️  ROTAS AÉREAS ENTRE AEROPORTOS")
    print("1. Adicionar aeroporto")
    print("2. Adicionar rota de voo")
    print("3. Consultar voos de um aeroporto")
    print("4. Verificar voo direto")
    print("5. Calcular caminho mais rápido (Dijkstra)")
    print("0. Sair")

def main():
    g = Grafo()

    # Adicionando aeroportos iniciais
    g.adicionar_aeroporto("GRU")
    g.adicionar_aeroporto("GIG")
    g.adicionar_aeroporto("BSB")
    g.adicionar_aeroporto("SSA")

    # Adicionando voos
    g.adicionar_rota("GRU", "GIG", 1.5)
    g.adicionar_rota("GIG", "BSB", 2.0)
    g.adicionar_rota("BSB", "SSA", 2.5)
    g.adicionar_rota("GRU", "BSB", 3.0)

    while True:
        menu()
        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            codigo = input("Digite o código do aeroporto (ex: GRU): ").upper()
            g.adicionar_aeroporto(codigo)

        elif opcao == "2":
            origem = input("Origem: ").upper()
            destino = input("Destino: ").upper()
            tempo = float(input("Tempo de voo (em horas): "))
            g.adicionar_rota(origem, destino, tempo)

        elif opcao == "3":
            origem = input("Aeroporto de origem: ").upper()
            g.consultar_voos(origem)

        elif opcao == "4":
            origem = input("Origem: ").upper()
            destino = input("Destino: ").upper()
            g.verificar_voo_direto(origem, destino)

        elif opcao == "5":
            inicio = input("Aeroporto inicial: ").upper()
            g.dijkstra(inicio)

        elif opcao == "0":
            print("Encerrando o programa...")
            break

        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()