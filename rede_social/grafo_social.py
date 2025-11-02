# grafo_social.py
# ======================================
# Grafo: Rede Social de Usuários
# ======================================

class RedeSocial:
    def __init__(self):
        # Dicionário: {'Ana': {'Bruno', 'Carlos'}, 'Bruno': {'Ana'}}
        self.usuarios = {}

    def adicionar_usuario(self, nome):
        if nome not in self.usuarios:
            self.usuarios[nome] = set()
            print(f"Usuário '{nome}' adicionado à rede.")
        else:
            print("Esse usuário já existe.")

    def remover_usuario(self, nome):
        if nome in self.usuarios:
            self.usuarios.pop(nome)
            for amigos in self.usuarios.values():
                amigos.discard(nome)
            print(f"Usuário '{nome}' removido.")
        else:
            print("Usuário não encontrado.")

    def adicionar_amizade(self, nome1, nome2):
        if nome1 in self.usuarios and nome2 in self.usuarios:
            self.usuarios[nome1].add(nome2)
            self.usuarios[nome2].add(nome1)
            print(f"{nome1} e {nome2} agora são amigos!")
        else:
            print("Um dos usuários não existe.")

    def remover_amizade(self, nome1, nome2):
        if nome1 in self.usuarios and nome2 in self.usuarios[nome1]:
            self.usuarios[nome1].remove(nome2)
            self.usuarios[nome2].remove(nome1)
            print(f"{nome1} e {nome2} deixaram de ser amigos.")
        else:
            print("Amizade não encontrada.")

    def listar_amigos(self, nome):
        if nome in self.usuarios:
            amigos = self.usuarios[nome]
            if amigos:
                print(f"Amigos de {nome}: {', '.join(amigos)}")
            else:
                print(f"{nome} ainda não tem amigos.")
        else:
            print("Usuário não encontrado.")

    def verificar_conexao(self, nome1, nome2):
        if nome1 in self.usuarios and nome2 in self.usuarios:
            if nome2 in self.usuarios[nome1]:
                print(f"{nome1} e {nome2} são amigos.")
            else:
                print(f"{nome1} e {nome2} NÃO são amigos.")
        else:
            print("Um dos usuários não existe.")

    def sugerir_amigos(self, nome):
        if nome not in self.usuarios:
            print("Usuário não encontrado.")
            return

        sugestoes = set()
        for amigo in self.usuarios[nome]:
            for amigo_do_amigo in self.usuarios[amigo]:
                if amigo_do_amigo != nome and amigo_do_amigo not in self.usuarios[nome]:
                    sugestoes.add(amigo_do_amigo)

        if sugestoes:
            print(f"Sugestões de amizade para {nome}: {', '.join(sugestoes)}")
        else:
            print(f"Sem sugestões para {nome} no momento.")

    def grau_influencia(self, nome):
        if nome in self.usuarios:
            grau = len(self.usuarios[nome])
            print(f"{nome} tem {grau} amigo(s).")
        else:
            print("Usuário não encontrado.")