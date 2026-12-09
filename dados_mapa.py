"""Conjunto de dados fictício inicial para o Tema 6 — Exploração de um mapa de jogo."""

from __future__ import annotations

from typing import Optional

from estruturas import GrafoMapa

ORIGEM_PADRAO = "Entrada"
DESTINO_PADRAO = "Saida"
CREDENCIAL_INICIAL = "Cartao_Alfa"

SALAS_INICIAIS: list[tuple[str, str]] = [
    ("Entrada", "Portão principal onde o jogador inicia a exploração"),
    ("Saguao", "Saguão central que distribui o acesso às alas do complexo"),
    ("Arquivo", "Sala de arquivos antigos com registros da estação"),
    ("Laboratorio", "Laboratório de pesquisa e experimentos"),
    ("Arsenal", "Arsenal de equipamentos táticos"),
    ("Cripta", "Passagem subterrânea sob a ala leste"),
    ("Sala_Controle", "Sala de controle de segurança e acesso direto à saída"),
    ("Observatorio", "Observatório da torre superior"),
    ("Cofre", "Câmara blindada com itens especiais"),
    ("Saida", "Portal de saída do mapa"),
]

# Cada tupla define (sala_a, sala_b, credencial_exigida) em passagens de mão dupla.
# None indica passagem livre (não exige credencial).
PASSAGENS_INICIAIS: list[tuple[str, str, Optional[str]]] = [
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


def construir_mapa_inicial() -> GrafoMapa:
    """Cria e preenche o grafo com o conjunto inicial de 10 salas e 13 passagens."""
    mapa = GrafoMapa()
    for nome, descricao in SALAS_INICIAIS:
        mapa.adicionar_sala(nome, descricao)

    for origem, destino, credencial in PASSAGENS_INICIAIS:
        mapa.adicionar_passagem(origem, destino, credencial, bidirecional=True)

    return mapa
