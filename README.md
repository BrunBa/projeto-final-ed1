# Projeto Final — Aplicações de Grafos (Estruturas de Dados I)

**Tema escolhido:** Tema 6 — Exploração de um mapa de jogo  
**Professor:** Prof. Dr. Otávio Calaça Xavier  

---

## Integrantes do Grupo e Contribuições

> **Atenção:** Preencham os nomes dos quatro integrantes e suas respectivas contribuições antes de enviar o arquivo ZIP pelo SIGAA.

| Integrante | Contribuição |
|---|---|
| [PREENCHER: Integrante 1] | Modelagem do mapa (salas e passagens) e TAD `GrafoMapa` |
| [PREENCHER: Integrante 2] | Implementação dos TADs `Pilha` e `Fila`, além da DFS e BFS |
| [PREENCHER: Integrante 3] | Menu interativo no terminal e tratamento de erros/casos especiais |
| [PREENCHER: Integrante 4] | Testes automatizados e documentação dos cenários no README |

---

## Como Executar o Programa

Requisitos: **Python 3** (testado em Python 3.15, utilizando apenas biblioteca padrão).

1. **Executar o menu interativo no terminal:**
   ```bash
   python3 main.py
   ```

2. **Executar a demonstração automática dos cenários do relatório:**
   ```bash
   python3 main.py --demo
   ```

3. **Executar os testes unitários e de integração:**
   ```bash
   python3 -m unittest test_grafo.py -v
   ```

---

## Estrutura dos Arquivos

- `estruturas.py`: implementação dos TADs `Pilha` (LIFO), `Fila` (FIFO) e `GrafoMapa` (lista de adjacência), com os métodos `consultar_vizinhos`, `dfs_alcancaveis` e `bfs_menor_caminho`.
- `dados_mapa.py`: conjunto de dados inicial com 10 salas e 13 passagens (`construir_mapa_inicial`).
- `main.py`: interface de menu simples no terminal (consulta o caminho mais curto de `Entrada` até `Saida`, exibe as salas alcançáveis a partir de `Entrada` e lista o mapa) e modo de demonstração (`--demo`).
- `test_grafo.py`: suíte de testes com `unittest` cobrindo TADs, cenários, DFS, BFS e casos especiais.

---

## Modelagem do Problema e Regra Aplicada

- **Vértices (10 salas):** representam os ambientes de um mapa de jogo (`Entrada`, `Saguao`, `Arquivo`, `Laboratorio`, `Arsenal`, `Cripta`, `Sala_Controle`, `Observatorio`, `Cofre`, `Saida`).
- **Arestas (13 passagens de mão dupla):** representam conexões diretas entre salas. Cada passagem é **livre** (`None`) ou exige uma **credencial específica** (`Cartao_Alfa`, `Chave_Beta` ou `Passe_Gama`).
- **Representação:** lista de adjacência (`dict[str, list[Passagem]]`) encapsulada no TAD `GrafoMapa`.
- **Regra do Tema 6:** antes de consultar o caminho mais curto até `Saida` ou as salas alcançáveis a partir de `Entrada`, o jogador escolhe uma credencial (ou informa que está **sem credencial**). Durante toda a execução da busca, a credencial escolhida permanece a mesma.

### Mapa Inicial (Lista de Conexões)

| Sala A | Sala B | Exigência |
|---|---|---|
| `Entrada` | `Saguao` | Livre |
| `Entrada` | `Arquivo` | Livre |
| `Saguao` | `Laboratorio` | Livre |
| `Saguao` | `Sala_Controle` | `Cartao_Alfa` |
| `Sala_Controle` | `Saida` | `Cartao_Alfa` |
| `Arquivo` | `Cofre` | `Cartao_Alfa` |
| `Arquivo` | `Cripta` | `Chave_Beta` |
| `Cripta` | `Arsenal` | Livre |
| `Arsenal` | `Observatorio` | `Chave_Beta` |
| `Observatorio` | `Saida` | `Chave_Beta` |
| `Laboratorio` | `Observatorio` | `Passe_Gama` |
| `Laboratorio` | `Arsenal` | `Passe_Gama` |
| `Arsenal` | `Cofre` | `Passe_Gama` |

---

## Cenários Demonstrados (Seção 2)

Todas as três situações utilizam o **mesmo par de origem e destino**:
- **Origem:** `Entrada`
- **Destino:** `Saida`

### Situação 1 — Configuração inicial (`Cartao_Alfa`)
- **Configuração usada:** jogador portando a credencial `Cartao_Alfa` (passagens livres e passagens de `Cartao_Alfa` abertas).
- **Entrada:** origem `Entrada`, destino `Saida`, credencial `Cartao_Alfa`.
- **Resultado BFS (menor caminho):**
  - Sequência: `Entrada -> Saguao -> Sala_Controle -> Saida`
  - Quantidade de ligações (arestas): **3 arestas**
- **Conferência DFS (a partir de `Entrada`):**
  - 7 salas alcançáveis (visitadas uma única vez): `Entrada -> Saguao -> Laboratorio -> Sala_Controle -> Saida -> Arquivo -> Cofre`

### Situação 2 — Mudança com alternativa (`Chave_Beta`)
- **Configuração usada:** troca para a credencial `Chave_Beta` (as passagens de `Cartao_Alfa` passam a ficar bloqueadas, invalidando o caminho inicial via `Sala_Controle`, mas abrindo a rota pela ala leste).
- **Entrada:** origem `Entrada`, destino `Saida`, credencial `Chave_Beta`.
- **Resultado BFS (menor caminho):**
  - Sequência: `Entrada -> Arquivo -> Cripta -> Arsenal -> Observatorio -> Saida`
  - Quantidade de ligações (arestas): **5 arestas**
- **Conferência DFS (a partir de `Entrada`):**
  - 8 salas alcançáveis (visitadas uma única vez): `Entrada -> Saguao -> Laboratorio -> Arquivo -> Cripta -> Arsenal -> Observatorio -> Saida`

### Situação 3 — Mudança sem alternativa (`Sem credencial`)
- **Configuração usada:** jogador sem nenhuma credencial (`Sem credencial`), permitindo atravessar apenas passagens livres.
- **Entrada:** origem `Entrada`, destino `Saida`, credencial `Sem credencial`.
- **Resultado BFS (menor caminho):**
  - O programa informa que o destino é **inalcançável**: `Destino 'Saida' é INALCANÇÁVEL com essa credencial.`
- **Conferência DFS (a partir de `Entrada`):**
  - 4 salas alcançáveis (visitadas uma única vez): `Entrada -> Saguao -> Laboratorio -> Arquivo`

### Teste com Identificador Inexistente (TAD `GrafoMapa` / testes)
- **Entrada:** consulta ao TAD utilizando a sala `Sala_Fantasma`.
- **Resultado (`SalaInexistenteError`):**
  - `"Sala 'Sala_Fantasma' não existe no mapa."`
