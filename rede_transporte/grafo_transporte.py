# grafo_transporte.py
# ==========================================
# Grafo de Transporte Público (ônibus/metrô)
# ==========================================

import heapq  # usado no algoritmo de Dijkstra

class GrafoTransporte:
    def __init__(self):
        # Estrutura: {'Estação A': {'Estação B': 10, 'Estação C': 15}}
        self.estacoes = {}

    def adicionar_estacao(self, nome):
        if nome not in self.estacoes:
            self.estacoes[nome] = {}
            print(f"Estação '{nome}' adicionada.")
        else:
            print("Essa estação já existe.")

    def remover_estacao(self, nome):
        if nome in self.estacoes:
            self.estacoes.pop(nome)
            for e in self.estacoes:
                self.estacoes[e].pop(nome, None)
            print(f"Estação '{nome}' removida.")
        else:
            print("Estação não encontrada.")

    def adicionar_conexao(self, origem, destino, tempo):
        if origem in self.estacoes and destino in self.estacoes:
            self.estacoes[origem][destino] = tempo
            print(f"Conexão {origem} -> {destino} adicionada ({tempo} min).")
        else:
            print("Erro: uma das estações não existe.")

    def remover_conexao(self, origem, destino):
        if origem in self.estacoes and destino in self.estacoes[origem]:
            self.estacoes[origem].pop(destino)
            print(f"Conexão {origem} -> {destino} removida.")
        else:
            print("Conexão não encontrada.")

    def consultar_rotas(self, origem):
        if origem not in self.estacoes:
            print("Estação não encontrada.")
            return
        if not self.estacoes[origem]:
            print(f"Não há conexões saindo de {origem}.")
        else:
            print(f"Rotas a partir de {origem}:")
            for destino, tempo in self.estacoes[origem].items():
                print(f" - {origem} -> {destino} ({tempo} min)")

    def verificar_conexao(self, origem, destino):
        if destino in self.estacoes.get(origem, {}):
            print(f"Existe conexão direta de {origem} para {destino}.")
        else:
            print(f"Não há conexão direta entre {origem} e {destino}.")

    def dijkstra(self, inicio):
        dist = {v: float('inf') for v in self.estacoes}
        dist[inicio] = 0
        fila = [(0, inicio)]

        while fila:
            tempo_atual, atual = heapq.heappop(fila)
            for vizinho, tempo in self.estacoes[atual].items():
                novo_tempo = tempo_atual + tempo
                if novo_tempo < dist[vizinho]:
                    dist[vizinho] = novo_tempo
                    heapq.heappush(fila, (novo_tempo, vizinho))

        print("\n⏱️ Menor tempo de trajeto a partir de", inicio)
        for estacao, tempo in dist.items():
            print(f" - {estacao}: {tempo} min")