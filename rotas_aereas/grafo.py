# grafo.py
# ===================================
# Aqui vamos criar uma classe chamada Grafo
# Ela serve para armazenar aeroportos e voos

class Grafo:
    def __init__(self):
        # Dicionário: { "GRU": {"GIG": 1.5, "BSB": 3.0} }
        self.vertices = {}

    def adicionar_aeroporto(self, codigo):
        if codigo not in self.vertices:
            self.vertices[codigo] = {}
            print(f"Aeroporto {codigo} adicionado.")
        else:
            print("Esse aeroporto já existe!")

    def adicionar_rota(self, origem, destino, tempo):
        # Verifica se os aeroportos existem
        if origem in self.vertices and destino in self.vertices:
            self.vertices[origem][destino] = tempo
            print(f"Rota {origem} -> {destino} adicionada ({tempo}h).")
        else:
            print("Erro: um dos aeroportos não existe!")

    def consultar_voos(self, origem):
        if origem not in self.vertices:
            print("Aeroporto não encontrado.")
            return

        if not self.vertices[origem]:
            print(f"Não há voos saindo de {origem}.")
        else:
            print(f"Voos saindo de {origem}:")
            for destino, tempo in self.vertices[origem].items():
                print(f"  - {origem} -> {destino} ({tempo}h)")

    def verificar_voo_direto(self, origem, destino):
        if destino in self.vertices.get(origem, {}):
            print(f"Existe voo direto de {origem} para {destino}.")
        else:
            print(f"Não existe voo direto entre {origem} e {destino}.")

    def dijkstra(self, inicio):
        import heapq  # biblioteca que ajuda a achar o menor caminho

        # Cria um dicionário com todas as distâncias como infinito
        distancias = {v: float('inf') for v in self.vertices}
        distancias[inicio] = 0

        fila = [(0, inicio)]  # fila de prioridades/

        while fila:
            tempo_atual, atual = heapq.heappop(fila)
            for vizinho, tempo in self.vertices[atual].items():
                novo_tempo = tempo_atual + tempo
                if novo_tempo < distancias[vizinho]:
                    distancias[vizinho] = novo_tempo
                    heapq.heappush(fila, (novo_tempo, vizinho))

        print("\nMenor tempo de voo a partir de", inicio)
        for aeroporto, tempo in distancias.items():
            print(f" - {aeroporto}: {tempo}h")