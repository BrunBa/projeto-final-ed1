"""Programa principal com menu simples no terminal para o Tema 6 (Mapa de Jogo)."""

from __future__ import annotations

import sys
from typing import Optional

from dados_mapa import DESTINO_PADRAO, ORIGEM_PADRAO, construir_mapa_inicial
from estruturas import GrafoMapa


def formatar_credencial(credencial: Optional[str]) -> str:
    """Retorna uma representação legível para a credencial escolhida."""
    return credencial if credencial is not None else "Sem credencial"


def escolher_credencial(credenciais_disponiveis: list[str]) -> Optional[str]:
    """Permite ao jogador escolher uma credencial ou informar que está sem nenhuma."""
    print("\nEscolha a credencial para a consulta:")
    print("  0 - Sem credencial (apenas passagens livres)")
    for indice, nome in enumerate(credenciais_disponiveis, start=1):
        print(f"  {indice} - {nome}")

    mapa_nomes = {c.casefold(): c for c in credenciais_disponiveis}

    while True:
        escolha = input("Opção de credencial: ").strip()
        if escolha == "0" or escolha.casefold() in {"nenhuma", "sem", "sem credencial"}:
            return None
        if escolha.isdigit():
            indice = int(escolha)
            if 1 <= indice <= len(credenciais_disponiveis):
                return credenciais_disponiveis[indice - 1]
        if escolha.casefold() in mapa_nomes:
            return mapa_nomes[escolha.casefold()]

        print("Opção inválida. Digite 0 ou o número/nome de uma credencial listada.")


def exibir_mapa(mapa: GrafoMapa) -> None:
    """Exibe as salas e passagens cadastradas no mapa."""
    print("\n=== Mapa do Jogo (Salas e Passagens) ===")
    for sala in mapa.listar_salas():
        print(f"- {sala}: {mapa.obter_descricao(sala)}")
        for passagem in mapa.obter_todas_conexoes(sala):
            exigencia = (
                f"exige {passagem.credencial_exigida}"
                if passagem.credencial_exigida
                else "Livre"
            )
            print(f"    -> {passagem.destino:<15} [{exigencia}]")


def consultar_menor_caminho_entrada_saida(mapa: GrafoMapa) -> None:
    """Consulta o caminho mais curto da Entrada até a Saida usando BFS."""
    credencial = escolher_credencial(mapa.listar_credenciais())
    caminho = mapa.bfs_menor_caminho(ORIGEM_PADRAO, DESTINO_PADRAO, credencial)

    print(
        f"\nCaminho mais curto de '{ORIGEM_PADRAO}' até '{DESTINO_PADRAO}' "
        f"({formatar_credencial(credencial)}):"
    )
    if caminho is None:
        print(
            f"  Destino '{DESTINO_PADRAO}' é INALCANÇÁVEL com essa credencial."
        )
        return

    print(f"  Sequência: {' -> '.join(caminho)}")
    print(f"  Passagens percorridas (arestas): {len(caminho) - 1}")


def consultar_salas_alcancaveis(mapa: GrafoMapa) -> None:
    """Exibe as salas alcançáveis a partir da Entrada usando DFS."""
    credencial = escolher_credencial(mapa.listar_credenciais())
    alcancaveis = mapa.dfs_alcancaveis(ORIGEM_PADRAO, credencial)

    print(
        f"\nSalas alcançáveis a partir de '{ORIGEM_PADRAO}' "
        f"({formatar_credencial(credencial)}):"
    )
    print(f"  Total: {len(alcancaveis)} sala(s)")
    print(f"  Salas: {' -> '.join(alcancaveis)}")


def executar_demonstracao(mapa: GrafoMapa) -> None:
    """Executa os três cenários obrigatórios de Entrada até Saida."""
    print("\n============================================================")
    print(f"DEMONSTRAÇÃO — '{ORIGEM_PADRAO}' -> '{DESTINO_PADRAO}'")
    print("============================================================")

    cenarios: list[tuple[str, Optional[str]]] = [
        ("Situação 1 — Configuração inicial", "Cartao_Alfa"),
        ("Situação 2 — Mudança com alternativa", "Chave_Beta"),
        ("Situação 3 — Mudança sem alternativa", None),
    ]

    for titulo, credencial in cenarios:
        print(f"\n[{titulo}] ({formatar_credencial(credencial)})")
        alcancaveis = mapa.dfs_alcancaveis(ORIGEM_PADRAO, credencial)
        print(
            f"  Salas alcançáveis ({len(alcancaveis)}): {' -> '.join(alcancaveis)}"
        )
        caminho = mapa.bfs_menor_caminho(ORIGEM_PADRAO, DESTINO_PADRAO, credencial)
        if caminho is None:
            print("  Menor caminho: Destino INALCANÇÁVEL.")
        else:
            print(f"  Menor caminho: {' -> '.join(caminho)} ({len(caminho) - 1} arestas)")
    print("============================================================")


def executar_menu(mapa: GrafoMapa) -> None:
    """Executa o menu simples no terminal."""
    print("Explorador de Mapa de Jogo (ED1 — Tema 6)")

    while True:
        print("\n------------------------------------------------------------")
        print(f"1 - Consultar caminho mais curto ({ORIGEM_PADRAO} -> {DESTINO_PADRAO})")
        print(f"2 - Exibir salas alcançáveis (a partir de {ORIGEM_PADRAO})")
        print("3 - Exibir salas e passagens do mapa")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            consultar_menor_caminho_entrada_saida(mapa)
        elif opcao == "2":
            consultar_salas_alcancaveis(mapa)
        elif opcao == "3":
            exibir_mapa(mapa)
        elif opcao == "0":
            print("Encerrando o programa. Até mais!")
            break
        else:
            print("Opção inválida. Digite 0, 1, 2 ou 3.")


def main(argv: Optional[list[str]] = None) -> int:
    """Ponto de entrada do programa."""
    args = sys.argv[1:] if argv is None else argv
    mapa = construir_mapa_inicial()

    if "--demo" in args:
        executar_demonstracao(mapa)
        return 0

    try:
        executar_menu(mapa)
    except (KeyboardInterrupt, EOFError):
        print("\nExecução interrompida pelo usuário.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
