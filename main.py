import networkx as nx
import matplotlib.pyplot as plt

# Função para verificar condição de Dirac
def aplica_dirac(G):
    n = G.number_of_nodes()
    delta = min(dict(G.degree()).values())
    condicao = delta >= n/2
    return condicao, n, delta

# Função para desenhar um grafo em um eixo específico
def draw_graph_subplot(G, ax, title):
    cond, n, delta = aplica_dirac(G)
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos,
            with_labels=True,
            node_color="skyblue",
            node_size=1000,
            edge_color="gray",
            font_size=10,
            ax=ax)
    status = "Satisfaz Dirac → Hamiltoniano" if cond else "Não satisfaz Dirac"
    ax.set_title(f"{title}\n(n={n}, δ={delta}) → {status}", fontsize=10)

# Criando os grafos
n1 = 6
K = nx.complete_graph(n1)

m = 4
Km_m1 = nx.complete_bipartite_graph(m, m+1)

# Plotando lado a lado
fig, axes = plt.subplots(1, 2, figsize=(12,6))  # 1 linha, 2 colunas
draw_graph_subplot(K, axes[0], f"Grafo completo K_{n1}")
draw_graph_subplot(Km_m1, axes[1], f"Grafo bipartido K_{{{m},{m+1}}}")

plt.tight_layout()
plt.show()
