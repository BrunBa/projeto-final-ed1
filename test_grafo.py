"""Testes unitários e de integração para os TADs e cenários do Tema 6."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from dados_mapa import DESTINO_PADRAO, ORIGEM_PADRAO, construir_mapa_inicial
from estruturas import (
    EstruturaVaziaError,
    Fila,
    GrafoMapa,
    Pilha,
    SalaInexistenteError,
)
from main import main


class TestPilhaEFila(unittest.TestCase):
    """Testa as operações básicas dos TADs Pilha e Fila."""

    def test_pilha_lifo(self) -> None:
        pilha: Pilha[str] = Pilha()
        self.assertTrue(pilha.esta_vazia())
        self.assertEqual(len(pilha), 0)

        pilha.empilhar("A")
        pilha.empilhar("B")
        pilha.empilhar("C")
        self.assertFalse(pilha.esta_vazia())
        self.assertEqual(len(pilha), 3)
        self.assertEqual(pilha.topo(), "C")

        self.assertEqual(pilha.desempilhar(), "C")
        self.assertEqual(pilha.desempilhar(), "B")
        self.assertEqual(pilha.desempilhar(), "A")
        self.assertTrue(pilha.esta_vazia())

        with self.assertRaises(EstruturaVaziaError):
            pilha.desempilhar()
        with self.assertRaises(EstruturaVaziaError):
            pilha.topo()

    def test_fila_fifo(self) -> None:
        fila: Fila[int] = Fila()
        self.assertTrue(fila.esta_vazia())
        self.assertEqual(len(fila), 0)

        fila.enfileirar(10)
        fila.enfileirar(20)
        fila.enfileirar(30)
        self.assertFalse(fila.esta_vazia())
        self.assertEqual(len(fila), 3)
        self.assertEqual(fila.frente(), 10)

        self.assertEqual(fila.desenfileirar(), 10)
        self.assertEqual(fila.desenfileirar(), 20)
        self.assertEqual(fila.desenfileirar(), 30)
        self.assertTrue(fila.esta_vazia())

        with self.assertRaises(EstruturaVaziaError):
            fila.desenfileirar()
        with self.assertRaises(EstruturaVaziaError):
            fila.frente()


class TestGrafoMapaCenarios(unittest.TestCase):
    """Testa modelagem, vizinhos, DFS, BFS e casos especiais no mapa do jogo."""

    def setUp(self) -> None:
        self.mapa: GrafoMapa = construir_mapa_inicial()

    def test_quantidade_vertices(self) -> None:
        salas = self.mapa.listar_salas()
        self.assertGreaterEqual(len(salas), 8)
        self.assertLessEqual(len(salas), 12)
        self.assertEqual(len(salas), 10)

    def test_consultar_vizinhos_por_credencial(self) -> None:
        vizinhos_sem = [p.destino for p in self.mapa.consultar_vizinhos("Saguao", None)]
        self.assertEqual(vizinhos_sem, ["Entrada", "Laboratorio"])

        vizinhos_alfa = [
            p.destino for p in self.mapa.consultar_vizinhos("Saguao", "Cartao_Alfa")
        ]
        self.assertEqual(vizinhos_alfa, ["Entrada", "Laboratorio", "Sala_Controle"])

    def test_cenario_1_configuracao_inicial_cartao_alfa(self) -> None:
        caminho = self.mapa.bfs_menor_caminho(
            ORIGEM_PADRAO, DESTINO_PADRAO, "Cartao_Alfa"
        )
        self.assertEqual(
            caminho,
            ["Entrada", "Saguao", "Sala_Controle", "Saida"],
        )
        assert caminho is not None
        self.assertEqual(len(caminho) - 1, 3)

        alcancaveis = self.mapa.dfs_alcancaveis(ORIGEM_PADRAO, "Cartao_Alfa")
        self.assertEqual(len(alcancaveis), len(set(alcancaveis)))
        self.assertEqual(
            set(alcancaveis),
            {
                "Entrada",
                "Saguao",
                "Laboratorio",
                "Sala_Controle",
                "Saida",
                "Arquivo",
                "Cofre",
            },
        )

    def test_cenario_2_mudanca_com_alternativa_chave_beta(self) -> None:
        caminho = self.mapa.bfs_menor_caminho(
            ORIGEM_PADRAO, DESTINO_PADRAO, "Chave_Beta"
        )
        self.assertEqual(
            caminho,
            ["Entrada", "Arquivo", "Cripta", "Arsenal", "Observatorio", "Saida"],
        )
        assert caminho is not None
        self.assertEqual(len(caminho) - 1, 5)

        alcancaveis = self.mapa.dfs_alcancaveis(ORIGEM_PADRAO, "Chave_Beta")
        self.assertEqual(len(alcancaveis), len(set(alcancaveis)))
        self.assertEqual(
            set(alcancaveis),
            {
                "Entrada",
                "Saguao",
                "Laboratorio",
                "Arquivo",
                "Cripta",
                "Arsenal",
                "Observatorio",
                "Saida",
            },
        )

    def test_cenario_3_sem_credencial_inalcancavel(self) -> None:
        caminho = self.mapa.bfs_menor_caminho(ORIGEM_PADRAO, DESTINO_PADRAO, None)
        self.assertIsNone(caminho)

        alcancaveis = self.mapa.dfs_alcancaveis(ORIGEM_PADRAO, None)
        self.assertEqual(len(alcancaveis), len(set(alcancaveis)))
        self.assertEqual(
            set(alcancaveis),
            {"Entrada", "Saguao", "Laboratorio", "Arquivo"},
        )

    def test_origem_igual_destino(self) -> None:
        caminho = self.mapa.bfs_menor_caminho("Entrada", "Entrada", None)
        self.assertEqual(caminho, ["Entrada"])

    def test_vertices_inexistentes(self) -> None:
        with self.assertRaises(SalaInexistenteError):
            self.mapa.consultar_vizinhos("Sala_Fantasma", None)
        with self.assertRaises(SalaInexistenteError):
            self.mapa.dfs_alcancaveis("Sala_Fantasma", "Cartao_Alfa")
        with self.assertRaises(SalaInexistenteError):
            self.mapa.bfs_menor_caminho("Sala_Fantasma", "Saida", "Cartao_Alfa")
        with self.assertRaises(SalaInexistenteError):
            self.mapa.bfs_menor_caminho("Entrada", "Destino_Invalido", "Cartao_Alfa")


class TestCLI(unittest.TestCase):
    """Testa o modo de demonstração e o menu simples no terminal."""

    def test_modo_demo(self) -> None:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            codigo = main(["--demo"])
        saida = buffer.getvalue()

        self.assertEqual(codigo, 0)
        self.assertIn("Salas alcançáveis (7):", saida)
        self.assertIn("Entrada -> Saguao -> Sala_Controle -> Saida (3 arestas)", saida)
        self.assertIn("Salas alcançáveis (8):", saida)
        self.assertIn(
            "Entrada -> Arquivo -> Cripta -> Arsenal -> Observatorio -> Saida (5 arestas)",
            saida,
        )
        self.assertIn("Salas alcançáveis (4):", saida)
        self.assertIn("Destino INALCANÇÁVEL", saida)

    def test_menu_interativo_simples(self) -> None:
        # Sequência: caminho mais curto com Cartao_Alfa (1 -> 1), com Chave_Beta (1 -> 2),
        # sem credencial (1 -> 0), salas alcançáveis sem credencial (2 -> 0),
        # exibir mapa (3), sair (0)
        entradas = iter(["1", "1", "1", "2", "1", "0", "2", "0", "3", "0"])
        buffer = io.StringIO()
        with patch("builtins.input", lambda _prompt="": next(entradas)):
            with redirect_stdout(buffer):
                codigo = main([])
        saida = buffer.getvalue()

        self.assertEqual(codigo, 0)
        self.assertIn("Entrada -> Saguao -> Sala_Controle -> Saida", saida)
        self.assertIn(
            "Entrada -> Arquivo -> Cripta -> Arsenal -> Observatorio -> Saida",
            saida,
        )
        self.assertIn("Destino 'Saida' é INALCANÇÁVEL", saida)
        self.assertIn("Total: 4 sala(s)", saida)
        self.assertIn("Mapa do Jogo (Salas e Passagens)", saida)


if __name__ == "__main__":
    unittest.main(verbosity=2)
