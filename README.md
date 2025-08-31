
# Dirac Graph Checker

Este repositório contém um exemplo em Python para verificar a **condição de Dirac** em grafos e visualizar os grafos lado a lado usando **NetworkX** e **Matplotlib**.

O Teorema de Dirac diz que se um grafo simples com \(n \ge 3\) vértices tiver grau mínimo de cada vértice \(\delta \ge n/2\), então ele possui um **ciclo hamiltoniano**.

---

## Conteúdo

- `main.py`: script principal que:
  - Cria grafos de exemplo (`K_n` e grafos bipartidos).  
  - Verifica se o grafo satisfaz a condição de Dirac.  
  - Plota os grafos lado a lado com informações sobre o grau mínimo e se satisfaz Dirac.

---

## Requisitos

- Python 3.7+
- Bibliotecas:
  - `networkx`
  - `matplotlib`

Você pode instalar as dependências usando:

```bash
pip install networkx matplotlib
````

---

## Uso

Para rodar o script:

```bash
python main.py
```

Isso irá abrir uma figura com dois grafos lado a lado, indicando se cada grafo satisfaz ou não a condição de Dirac.

---

## Exemplos de grafos

1. **Grafo completo $K_n$**: todos os vértices estão conectados entre si.
2. **Grafo bipartido completo $K_{m,m+1}$**: vértices divididos em dois conjuntos, com todas as conexões possíveis entre os conjuntos, mas nenhuma dentro do mesmo conjunto.

---

## Referência

* Teorema de Dirac: Dirac, G. A. (1952). Some theorems on abstract graphs. *Proceedings of the London Mathematical Society*, 2(3), 69–81.

---
