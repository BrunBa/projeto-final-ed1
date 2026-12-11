# Projeto Final - Estruturas de Dados I

Tema: Tema 6 - Exploração de um mapa de jogo

## Integrantes e contribuições

- BRENO CORDEIRO DE SOUZA: modelagem do mapa e TAD Grafo
- BRUNO BARRETO FERNANDES: implementação dos TADs Pilha e Fila
- CRISTIANO RIBEIRO SILVA: implementação das buscas DFS e BFS
- DERMIVAL BARBOSA DE OLIVEIRA FILHO: menu no terminal e validação dos cenários
- HEITOR ABREU TEIXEIRA DE LIMA: testes dos cenários e documentação no README

## Como executar

Arquivo principal: `main.py` (Python 3).

```
python3 main.py
```

No menu do terminal, a opção 6 executa automaticamente os cenários de teste do trabalho.

## Modelagem e regra aplicada

- Vértices (10): salas do mapa (`Entrada`, `Saguao`, `Arquivo`, `Laboratorio`, `Arsenal`, `Cripta`, `Sala_Controle`, `Observatorio`, `Cofre`, `Saida`).
- Arestas (13): passagens de mão dupla entre as salas. Cada passagem é livre ou exige uma credencial específica (`Cartao_Alfa`, `Chave_Beta` ou `Passe_Gama`).
- Estrutura: lista de adjacência dentro da classe `Grafo`, usando `Pilha` na DFS e `Fila` na BFS.
- Regra: antes de cada consulta, o jogador escolhe uma credencial ou informa que está sem nenhuma (`0 - Sem credencial`), e essa credencial permanece a mesma durante toda a busca.

## Cenários demonstrados (Entrada -> Saida)

1. Configuração inicial (`Cartao_Alfa`)
- Entrada: origem `Entrada`, destino `Saida`, credencial `Cartao_Alfa`
- BFS (menor caminho): `Entrada -> Saguao -> Sala_Controle -> Saida` (3 arestas)
- DFS (a partir de `Entrada`): 7 salas (`Entrada -> Saguao -> Laboratorio -> Sala_Controle -> Saida -> Arquivo -> Cofre`)

2. Mudança com alternativa (`Chave_Beta`)
- Entrada: origem `Entrada`, destino `Saida`, credencial `Chave_Beta`
- BFS (menor caminho): `Entrada -> Arquivo -> Cripta -> Arsenal -> Observatorio -> Saida` (5 arestas)
- DFS (a partir de `Entrada`): 8 salas (`Entrada -> Saguao -> Laboratorio -> Arquivo -> Cripta -> Arsenal -> Observatorio -> Saida`)

3. Mudança sem alternativa (`Sem credencial`)
- Entrada: origem `Entrada`, destino `Saida`, sem credencial
- BFS (menor caminho): destino `Saida` inalcançável
- DFS (a partir de `Entrada`): 4 salas (`Entrada -> Saguao -> Laboratorio -> Arquivo`)

4. Identificador inexistente
- Entrada: consulta usando `Sala_Fantasma`
- Saída: `Erro: Sala 'Sala_Fantasma' não existe no mapa.` seguido da lista de salas válidas
