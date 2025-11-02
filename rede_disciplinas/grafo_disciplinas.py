# grafo_disciplinas.py
# ==========================================
# Grafo de Disciplinas e Pré-requisitos
# ==========================================

class GrafoDisciplinas:
    def __init__(self):
        # Estrutura: {"Algoritmos": {"Estrutura de Dados"}}
        self.disciplinas = {}

    def adicionar_disciplina(self, nome):
        if nome not in self.disciplinas:
            self.disciplinas[nome] = set()
            print(f"Disciplina '{nome}' adicionada.")
        else:
            print("Essa disciplina já existe.")

    def remover_disciplina(self, nome):
        if nome in self.disciplinas:
            self.disciplinas.pop(nome)
            for deps in self.disciplinas.values():
                deps.discard(nome)
            print(f"Disciplina '{nome}' removida.")
        else:
            print("Disciplina não encontrada.")

    def adicionar_prerequisito(self, materia, prereq):
        if materia in self.disciplinas and prereq in self.disciplinas:
            self.disciplinas[materia].add(prereq)
            print(f"Pré-requisito '{prereq}' adicionado para '{materia}'.")
        else:
            print("Erro: uma das disciplinas não existe.")

    def remover_prerequisito(self, materia, prereq):
        if materia in self.disciplinas and prereq in self.disciplinas[materia]:
            self.disciplinas[materia].remove(prereq)
            print(f"Pré-requisito '{prereq}' removido de '{materia}'.")
        else:
            print("Pré-requisito não encontrado.")

    def consultar_prerequisitos(self, materia):
        if materia not in self.disciplinas:
            print("Disciplina não encontrada.")
            return

        prereqs = self.disciplinas[materia]
        if not prereqs:
            print(f"A disciplina '{materia}' não possui pré-requisitos.")
        else:
            print(f"Pré-requisitos de '{materia}': {', '.join(prereqs)}")

    def existe_dependencia(self, d1, d2):
        # Verifica se há caminho de d1 até d2
        visitado = set()

        def dfs(atual):
            if atual == d2:
                return True
            visitado.add(atual)
            for vizinho in self.disciplinas.get(atual, []):
                if vizinho not in visitado and dfs(vizinho):
                    return True
            return False

        if dfs(d1):
            print(f"Existe dependência entre '{d1}' e '{d2}'.")
        else:
            print(f"Não há dependência entre '{d1}' e '{d2}'.")

    def verificar_ciclo(self):
        visitado = set()
        pilha = set()

        def dfs(atual):
            if atual not in visitado:
                visitado.add(atual)
                pilha.add(atual)
                for vizinho in self.disciplinas.get(atual, []):
                    if vizinho not in visitado and dfs(vizinho):
                        return True
                    elif vizinho in pilha:
                        return True
            pilha.remove(atual)
            return False

        for disciplina in self.disciplinas:
            if dfs(disciplina):
                print("⚠️  Há ciclo! (pré-requisito circular inválido)")
                return True
        print("✅ Nenhum ciclo detectado.")
        return False

    def ordem_topologica(self):
        # Gera uma ordem de disciplinas que respeita os pré-requisitos
        indegree = {d: 0 for d in self.disciplinas}
        for prereqs in self.disciplinas.values():
            for p in prereqs:
                indegree[p] += 1

        fila = [d for d in indegree if indegree[d] == 0]
        ordem = []

        while fila:
            atual = fila.pop(0)
            ordem.append(atual)
            for vizinho in self.disciplinas:
                if atual in self.disciplinas[vizinho]:
                    indegree[vizinho] -= 1
                    if indegree[vizinho] == 0:
                        fila.append(vizinho)

        if len(ordem) == len(self.disciplinas):
            print("📚 Ordem sugerida das disciplinas:")
            print(" → ".join(ordem))
        else:
            print("⚠️  Não é possível gerar ordem (há ciclos).")