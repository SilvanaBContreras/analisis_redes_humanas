# Girvan-Newman completo (exacto) sobre la componente gigante de Email-EU, con igraph
import time, json
import numpy as np
import networkx as nx
import igraph as ig

aristas = np.loadtxt('datasets/email.txt', dtype=int)
grafo_email = nx.Graph(); grafo_email.add_edges_from(aristas)
grafo_email.remove_edges_from(nx.selfloop_edges(grafo_email))
email_giant = grafo_email.subgraph(max(nx.connected_components(grafo_email), key=len)).copy()

nodos_ordenados = sorted(email_giant.nodes())
indice_nodo = {n: i for i, n in enumerate(nodos_ordenados)}
grafo_ig = ig.Graph(n=len(nodos_ordenados), edges=[(indice_nodo[u], indice_nodo[v]) for u, v in email_giant.edges()])

inicio = time.time()
dendrograma_gn = grafo_ig.community_edge_betweenness(directed=False)
segundos = time.time() - inicio

curva_modularidad = []
for n_comunidades in range(1, 301):
    particion = dendrograma_gn.as_clustering(n_comunidades)
    curva_modularidad.append((n_comunidades, particion.modularity))
n_optimo = dendrograma_gn.optimal_count
particion_optima = dendrograma_gn.as_clustering(n_optimo)
json.dump({'segundos': segundos, 'n_optimo': n_optimo, 'modularidad_optima': particion_optima.modularity,
           'curva_modularidad': curva_modularidad,
           'particion_optima': {int(nodos_ordenados[i]): int(c) for i, c in enumerate(particion_optima.membership)},
           'tamanios': sorted(particion_optima.sizes(), reverse=True)},
          open('resultados/gn_email_completo.json', 'w'))
print('listo', segundos, n_optimo, particion_optima.modularity)
