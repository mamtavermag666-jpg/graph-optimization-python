import networkx as nx
import matplotlib.pyplot as plt
import random

# -----------------------------
# Create Random Graph
# -----------------------------

n = 10          # number of nodes
p = 0.4         # probability of edge creation

G = nx.erdos_renyi_graph(n, p)

# Ensure graph is connected
while not nx.is_connected(G):
    G = nx.erdos_renyi_graph(n, p)

# -----------------------------
# Assign Random Weights
# -----------------------------

for (u, v) in G.edges():
    G[u][v]['weight'] = random.randint(1, 10)

# -----------------------------
# Source and Target Nodes
# -----------------------------

source_node = 0
target_node = 7

# -----------------------------
# Compute Shortest Path
# -----------------------------

shortest_path = nx.dijkstra_path(
    G,
    source=source_node,
    target=target_node,
    weight='weight'
)

shortest_distance = nx.dijkstra_path_length(
    G,
    source=source_node,
    target=target_node,
    weight='weight'
)

# -----------------------------
# Print Results
# -----------------------------

print("Shortest Path:")
print(shortest_path)

print("\nShortest Distance:")
print(shortest_distance)

# -----------------------------
# Draw Graph
# -----------------------------

pos = nx.spring_layout(G, seed=42)

# Draw nodes
nx.draw_networkx_nodes(
    G,
    pos,
    node_size=700
)

# Draw labels
nx.draw_networkx_labels(
    G,
    pos
)

# Draw all edges
nx.draw_networkx_edges(
    G,
    pos
)

# Edge weights
edge_labels = nx.get_edge_attributes(G, 'weight')

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels
)

# -----------------------------
# Highlight Shortest Path
# -----------------------------

path_edges = list(zip(shortest_path, shortest_path[1:]))

nx.draw_networkx_edges(
    G,
    pos,
    edgelist=path_edges,
    width=4
)

# -----------------------------
# Title
# -----------------------------

plt.title("Random Graph Shortest Path Optimization")

plt.axis('off')

plt.show()