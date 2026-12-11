class Pilha:
    def __init__(self):
        self.itens = []

    def empilhar(self, item):
        self.itens.append(item)

    def desempilhar(self):
        if self.estaVazia():
            return None
        return self.itens.pop()

    def estaVazia(self):
        return len(self.itens) == 0


class Fila:
    def __init__(self):
        self.itens = []

    def enfileirar(self, item):
        self.itens.append(item)

    def desenfileirar(self):
        if self.estaVazia():
            return None
        return self.itens.pop(0)

    def estaVazia(self):
        return len(self.itens) == 0


class Grafo:
    def __init__(self):
        self.adjacencias = {}

    def adicionarSala(self, nome):
        if nome not in self.adjacencias:
            self.adjacencias[nome] = []

    def adicionarPassagem(self, salaA, salaB, credencial=None):
        if salaA not in self.adjacencias or salaB not in self.adjacencias:
            raise ValueError("Uma das salas informadas não existe no mapa.")
        self.adjacencias[salaA].append((salaB, credencial))
        self.adjacencias[salaB].append((salaA, credencial))

    def vizinhosDisponiveis(self, sala, credencial=None):
        if sala not in self.adjacencias:
            raise ValueError(f"Sala '{sala}' não existe no mapa.")
        disponiveis = []
        for vizinho, credExigida in self.adjacencias[sala]:
            if credExigida is None or credExigida == credencial:
                disponiveis.append(vizinho)
        return disponiveis

    def dfsAlcancaveis(self, origem, credencial=None):
        if origem not in self.adjacencias:
            raise ValueError(f"Sala '{origem}' não existe no mapa.")

        visitados = []
        pilha = Pilha()
        pilha.empilhar(origem)

        while not pilha.estaVazia():
            atual = pilha.desempilhar()
            if atual not in visitados:
                visitados.append(atual)
                vizinhos = self.vizinhosDisponiveis(atual, credencial)
                for vizinho in reversed(vizinhos):
                    if vizinho not in visitados:
                        pilha.empilhar(vizinho)

        return visitados

    def bfsMenorCaminho(self, origem, destino, credencial=None):
        if origem not in self.adjacencias:
            raise ValueError(f"Sala '{origem}' não existe no mapa.")
        if destino not in self.adjacencias:
            raise ValueError(f"Sala '{destino}' não existe no mapa.")

        visitados = [origem]
        anterior = {origem: None}
        fila = Fila()
        fila.enfileirar(origem)

        while not fila.estaVazia():
            atual = fila.desenfileirar()
            if atual == destino:
                caminho = []
                while atual is not None:
                    caminho.append(atual)
                    atual = anterior[atual]
                caminho.reverse()
                return caminho

            for vizinho in self.vizinhosDisponiveis(atual, credencial):
                if vizinho not in visitados:
                    visitados.append(vizinho)
                    anterior[vizinho] = atual
                    fila.enfileirar(vizinho)

        return None


def criarMapaInicial():
    mapa = Grafo()

    salas = [
        "Entrada",
        "Saguao",
        "Arquivo",
        "Laboratorio",
        "Arsenal",
        "Cripta",
        "Sala_Controle",
        "Observatorio",
        "Cofre",
        "Saida",
    ]
    for sala in salas:
        mapa.adicionarSala(sala)

    passagens = [
        ("Entrada", "Saguao", None),
        ("Entrada", "Arquivo", None),
        ("Saguao", "Laboratorio", None),
        ("Saguao", "Sala_Controle", "Cartao_Alfa"),
        ("Sala_Controle", "Saida", "Cartao_Alfa"),
        ("Arquivo", "Cofre", "Cartao_Alfa"),
        ("Arquivo", "Cripta", "Chave_Beta"),
        ("Cripta", "Arsenal", None),
        ("Arsenal", "Observatorio", "Chave_Beta"),
        ("Observatorio", "Saida", "Chave_Beta"),
        ("Laboratorio", "Observatorio", "Passe_Gama"),
        ("Laboratorio", "Arsenal", "Passe_Gama"),
        ("Arsenal", "Cofre", "Passe_Gama"),
    ]
    for salaA, salaB, credencial in passagens:
        mapa.adicionarPassagem(salaA, salaB, credencial)

    return mapa


def escolherCredencial():
    opcoes = {
        "0": None,
        "1": "Cartao_Alfa",
        "2": "Chave_Beta",
        "3": "Passe_Gama",
    }
    print("\nEscolha a credencial:")
    print("  0 - Sem credencial (apenas passagens livres)")
    print("  1 - Cartao_Alfa")
    print("  2 - Chave_Beta")
    print("  3 - Passe_Gama")

    while True:
        escolha = input("Opção: ").strip()
        if escolha in opcoes:
            return opcoes[escolha]
        print("Opção inválida. Digite 0, 1, 2 ou 3.")


def resolverSala(mapa, nome):
    texto = nome.strip()
    if texto in mapa.adjacencias:
        return texto
    for sala in mapa.adjacencias:
        if sala.lower() == texto.lower():
            return sala
    return texto


def lerSalaObrigatoria(mapa, prompt):
    texto = input(prompt).strip()
    while not texto:
        print("Informe o nome de uma sala.")
        texto = input(prompt).strip()
    return resolverSala(mapa, texto)


def consultarVizinhosSala(mapa, sala, credencial):
    nomeCred = credencial if credencial is not None else "Sem credencial"
    try:
        vizinhos = mapa.vizinhosDisponiveis(sala, credencial)
    except ValueError as erro:
        print(f"\nErro: {erro}")
        print("Salas válidas:", ", ".join(mapa.adjacencias.keys()))
        return

    print(f"\nVizinhos disponíveis de '{sala}' ({nomeCred}):")
    if not vizinhos:
        print("  Nenhuma passagem acessível com essa credencial.")
    else:
        print(" ", ", ".join(vizinhos))


def consultarAlcancaveisDfs(mapa, origem, credencial):
    nomeCred = credencial if credencial is not None else "Sem credencial"
    try:
        alcancaveis = mapa.dfsAlcancaveis(origem, credencial)
    except ValueError as erro:
        print(f"\nErro: {erro}")
        print("Salas válidas:", ", ".join(mapa.adjacencias.keys()))
        return

    print(f"\nSalas alcançáveis a partir de '{origem}' ({nomeCred}):")
    print(f"  Total: {len(alcancaveis)} sala(s)")
    print("  Salas:", " -> ".join(alcancaveis))


def consultarMenorCaminho(mapa, origem, destino, credencial):
    nomeCred = credencial if credencial is not None else "Sem credencial"
    try:
        caminho = mapa.bfsMenorCaminho(origem, destino, credencial)
    except ValueError as erro:
        print(f"\nErro: {erro}")
        print("Salas válidas:", ", ".join(mapa.adjacencias.keys()))
        return

    print(f"\nResultado de '{origem}' até '{destino}' ({nomeCred}):")
    if caminho is None:
        print(f"  Destino '{destino}' é INALCANÇÁVEL.")
    else:
        print("  Caminho:", " -> ".join(caminho))
        print("  Passagens (arestas):", len(caminho) - 1)


def exibirMapa(mapa):
    print("\nSalas e Passagens:")
    for sala, conexoes in mapa.adjacencias.items():
        print(f"- {sala}:")
        for vizinho, cred in conexoes:
            exigencia = cred if cred is not None else "Livre"
            print(f"    -> {vizinho} ({exigencia})")


def executarTestesTrabalho(mapa):
    print("\nTEstes dos cenários requeridos no trabalho")
    print("Par fixo: origem = 'Entrada' | destino = 'Saida'")

    cenarios = [
        (
            "Situação 1 — Configuração inicial",
            "Cartao_Alfa",
            ["Entrada", "Saguao", "Sala_Controle", "Saida"],
            7,
        ),
        (
            "Situação 2 — Mudança com alternativa",
            "Chave_Beta",
            ["Entrada", "Arquivo", "Cripta", "Arsenal", "Observatorio", "Saida"],
            8,
        ),
        (
            "Situação 3 — Mudança sem alternativa",
            None,
            None,
            4,
        ),
    ]

    todosOk = True
    for titulo, credencial, caminhoEsperado, qtdDfsEsperada in cenarios:
        print(f"\n[{titulo}]")
        consultarVizinhosSala(mapa, "Saguao", credencial)
        consultarAlcancaveisDfs(mapa, "Entrada", credencial)
        consultarMenorCaminho(mapa, "Entrada", "Saida", credencial)

        caminhoObtido = mapa.bfsMenorCaminho("Entrada", "Saida", credencial)
        dfsObtido = mapa.dfsAlcancaveis("Entrada", credencial)
        if caminhoObtido != caminhoEsperado or len(dfsObtido) != qtdDfsEsperada:
            todosOk = False
            print("  [FALHA] Resultado diferente do esperado.")
        else:
            print("  [OK] Cenário validado com sucesso.")

    print("\n[Teste com identificador inexistente]")
    consultarMenorCaminho(mapa, "Sala_Fantasma", "Saida", "Cartao_Alfa")

    if todosOk:
        print("\nRESUMO: Todos os cenários obrigatórios passaram.")
    else:
        print("\nRESUMO: Houve falha em um ou mais cenários.")


def main():
    mapa = criarMapaInicial()

    while True:
        print("\n")
        print("1 - Consultar caminho mais curto (Entrada -> Saida)")
        print("2 - Consultar caminho mais curto até vértices específicos")
        print("3 - Consultar vizinhos disponíveis de uma sala")
        print("4 - Exibir salas alcançáveis")
        print("5 - Exibir salas e passagens do mapa")
        print("6 - Executar testes dos cenários do trabalho")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            credencial = escolherCredencial()
            consultarMenorCaminho(mapa, "Entrada", "Saida", credencial)

        elif opcao == "2":
            credencial = escolherCredencial()
            origemTxt = input("\nSala de origem [Enter = Entrada]: ").strip()
            origem = resolverSala(mapa, origemTxt) if origemTxt else "Entrada"
            destino = lerSalaObrigatoria(mapa, "Sala de destino: ")
            consultarMenorCaminho(mapa, origem, destino, credencial)

        elif opcao == "3":
            credencial = escolherCredencial()
            sala = lerSalaObrigatoria(mapa, "\nInforme o nome da sala: ")
            consultarVizinhosSala(mapa, sala, credencial)

        elif opcao == "4":
            credencial = escolherCredencial()
            origemTxt = input("\nSala de origem [Enter = Entrada]: ").strip()
            origem = resolverSala(mapa, origemTxt) if origemTxt else "Entrada"
            consultarAlcancaveisDfs(mapa, origem, credencial)

        elif opcao == "5":
            exibirMapa(mapa)

        elif opcao == "6":
            executarTestesTrabalho(mapa)

        elif opcao == "0":
            print("Encerrando...")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
