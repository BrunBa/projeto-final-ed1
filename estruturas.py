"""Tipos Abstratos de Dados (TADs) para representação e busca em grafos.

Contém as implementações de Pilha, Fila e GrafoMapa (com lista de adjacência),
além dos algoritmos de Busca em Profundidade (DFS) e Busca em Largura (BFS)
adaptados ao Tema 6 — Exploração de um mapa de jogo.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class EstruturaVaziaError(IndexError):
    """Erro lançado ao tentar remover ou consultar o topo/frente de uma estrutura vazia."""


class SalaInexistenteError(KeyError):
    """Erro lançado quando uma sala informada não existe no grafo."""

    def __init__(self, sala: str) -> None:
        self.sala = sala
        super().__init__(f"Sala '{sala}' não existe no mapa.")


class _No(Generic[T]):
    """Nó interno simplesmente encadeado usado por Pilha e Fila."""

    __slots__ = ("valor", "proximo")

    def __init__(self, valor: T, proximo: Optional[_No[T]] = None) -> None:
        self.valor: T = valor
        self.proximo: Optional[_No[T]] = proximo


class Pilha(Generic[T]):
    """TAD Pilha (LIFO — Last In, First Out) implementada com encadeamento."""

    def __init__(self) -> None:
        self._topo: Optional[_No[T]] = None
        self._tamanho: int = 0

    def empilhar(self, item: T) -> None:
        """Insere um elemento no topo da pilha."""
        self._topo = _No(item, self._topo)
        self._tamanho += 1

    def desempilhar(self) -> T:
        """Remove e retorna o elemento do topo da pilha."""
        if self._topo is None:
            raise EstruturaVaziaError("A pilha está vazia.")
        valor = self._topo.valor
        self._topo = self._topo.proximo
        self._tamanho -= 1
        return valor

    def topo(self) -> T:
        """Retorna o elemento do topo sem removê-lo."""
        if self._topo is None:
            raise EstruturaVaziaError("A pilha está vazia.")
        return self._topo.valor

    def esta_vazia(self) -> bool:
        """Indica se a pilha não possui elementos."""
        return self._tamanho == 0

    def __len__(self) -> int:
        return self._tamanho


class Fila(Generic[T]):
    """TAD Fila (FIFO — First In, First Out) implementada com encadeamento."""

    def __init__(self) -> None:
        self._inicio: Optional[_No[T]] = None
        self._fim: Optional[_No[T]] = None
        self._tamanho: int = 0

    def enfileirar(self, item: T) -> None:
        """Insere um elemento no final da fila."""
        novo_no = _No(item)
        if self._fim is None:
            self._inicio = novo_no
            self._fim = novo_no
        else:
            self._fim.proximo = novo_no
            self._fim = novo_no
        self._tamanho += 1

    def desenfileirar(self) -> T:
        """Remove e retorna o elemento do início da fila."""
        if self._inicio is None:
            raise EstruturaVaziaError("A fila está vazia.")
        valor = self._inicio.valor
        self._inicio = self._inicio.proximo
        if self._inicio is None:
            self._fim = None
        self._tamanho -= 1
        return valor

    def frente(self) -> T:
        """Retorna o elemento do início da fila sem removê-lo."""
        if self._inicio is None:
            raise EstruturaVaziaError("A fila está vazia.")
        return self._inicio.valor

    def esta_vazia(self) -> bool:
        """Indica se a fila não possui elementos."""
        return self._tamanho == 0

    def __len__(self) -> int:
        return self._tamanho


@dataclass(frozen=True)
class Passagem:
    """Representa uma aresta na lista de adjacência do mapa do jogo."""

    destino: str
    credencial_exigida: Optional[str] = None

    def acessivel_com(self, credencial: Optional[str]) -> bool:
        """Verifica se a passagem pode ser atravessada com a credencial informada."""
        return self.credencial_exigida is None or self.credencial_exigida == credencial


class GrafoMapa:
    """TAD Grafo representado por lista de adjacência para exploração de mapa de jogo.

    Os vértices representam salas do mapa e as arestas representam passagens
    entre salas, que podem ser livres (``credencial_exigida=None``) ou exigir
    uma credencial específica.
    """

    def __init__(self) -> None:
        self._adjacencias: dict[str, list[Passagem]] = {}
        self._descricoes: dict[str, str] = {}

    def adicionar_sala(self, nome: str, descricao: str = "") -> None:
        """Adiciona uma sala (vértice) ao grafo, se ainda não existir."""
        nome_limpo = nome.strip()
        if not nome_limpo:
            raise ValueError("O identificador da sala não pode ser vazio.")
        if nome_limpo in self._adjacencias:
            raise ValueError(f"A sala '{nome_limpo}' já existe no mapa.")
        self._adjacencias[nome_limpo] = []
        self._descricoes[nome_limpo] = descricao.strip()

    def _garantir_sala(self, nome: str) -> None:
        """Valida se a sala existe no grafo."""
        if nome not in self._adjacencias:
            raise SalaInexistenteError(nome)

    def adicionar_passagem(
        self,
        origem: str,
        destino: str,
        credencial_exigida: Optional[str] = None,
        bidirecional: bool = True,
    ) -> None:
        """Adiciona uma passagem (aresta) entre duas salas existentes."""
        self._garantir_sala(origem)
        self._garantir_sala(destino)
        if origem == destino:
            raise ValueError("Não é permitido criar passagem de uma sala para ela mesma.")

        credencial = credencial_exigida.strip() if credencial_exigida else None
        self._inserir_aresta_unica(origem, destino, credencial)
        if bidirecional:
            self._inserir_aresta_unica(destino, origem, credencial)

    def _inserir_aresta_unica(
        self, origem: str, destino: str, credencial: Optional[str]
    ) -> None:
        """Insere a passagem na lista de adjacência evitando duplicatas exatas."""
        nova = Passagem(destino=destino, credencial_exigida=credencial)
        if nova not in self._adjacencias[origem]:
            self._adjacencias[origem].append(nova)

    def existe_sala(self, nome: str) -> bool:
        """Retorna True se a sala existir no mapa."""
        return nome in self._adjacencias

    def listar_salas(self) -> list[str]:
        """Retorna a lista de identificadores de todas as salas cadastradas."""
        return list(self._adjacencias.keys())

    def obter_descricao(self, sala: str) -> str:
        """Retorna a descrição de uma sala cadastrada."""
        self._garantir_sala(sala)
        return self._descricoes[sala]

    def listar_credenciais(self) -> list[str]:
        """Retorna todas as credenciais distintas exigidas pelas passagens do mapa."""
        credenciais: list[str] = []
        for passagens in self._adjacencias.values():
            for passagem in passagens:
                if (
                    passagem.credencial_exigida is not None
                    and passagem.credencial_exigida not in credenciais
                ):
                    credenciais.append(passagem.credencial_exigida)
        return credenciais

    def obter_todas_conexoes(self, sala: str) -> list[Passagem]:
        """Retorna todas as passagens que partem da sala, independentemente da credencial."""
        self._garantir_sala(sala)
        return list(self._adjacencias[sala])

    def consultar_vizinhos(
        self, sala: str, credencial: Optional[str] = None
    ) -> list[Passagem]:
        """Retorna as passagens disponíveis a partir da sala com a credencial informada."""
        self._garantir_sala(sala)
        return [
            passagem
            for passagem in self._adjacencias[sala]
            if passagem.acessivel_com(credencial)
        ]

    def dfs_alcancaveis(
        self, origem: str, credencial: Optional[str] = None
    ) -> list[str]:
        """Executa Busca em Profundidade (DFS) com Pilha mantendo a credencial fixa.

        Cada vértice alcançável é processado exatamente uma única vez.
        """
        self._garantir_sala(origem)

        visitados: set[str] = set()
        alcancaveis: list[str] = []
        pilha: Pilha[str] = Pilha()
        pilha.empilhar(origem)

        while not pilha.esta_vazia():
            atual = pilha.desempilhar()
            if atual in visitados:
                continue
            visitados.add(atual)
            alcancaveis.append(atual)

            vizinhos = self.consultar_vizinhos(atual, credencial)
            for passagem in reversed(vizinhos):
                if passagem.destino not in visitados:
                    pilha.empilhar(passagem.destino)

        return alcancaveis

    def bfs_menor_caminho(
        self, origem: str, destino: str, credencial: Optional[str] = None
    ) -> Optional[list[str]]:
        """Executa Busca em Largura (BFS) com Fila para achar o caminho com menos passagens.

        Retorna a sequência completa de salas da origem até o destino, ou ``None``
        se o destino for inalcançável com a credencial informada.
        """
        self._garantir_sala(origem)
        self._garantir_sala(destino)

        visitados: set[str] = {origem}
        predecessor: dict[str, Optional[str]] = {origem: None}
        fila: Fila[str] = Fila()
        fila.enfileirar(origem)

        while not fila.esta_vazia():
            atual = fila.desenfileirar()
            if atual == destino:
                return self._reconstruir_caminho(predecessor, destino)

            for passagem in self.consultar_vizinhos(atual, credencial):
                vizinho = passagem.destino
                if vizinho not in visitados:
                    visitados.add(vizinho)
                    predecessor[vizinho] = atual
                    fila.enfileirar(vizinho)

        return None

    @staticmethod
    def _reconstruir_caminho(
        predecessor: dict[str, Optional[str]], destino: str
    ) -> list[str]:
        """Reconstrói o caminho da origem até o destino usando o mapa de predecessores."""
        caminho: list[str] = []
        atual: Optional[str] = destino
        while atual is not None:
            caminho.append(atual)
            atual = predecessor[atual]
        caminho.reverse()
        return caminho
