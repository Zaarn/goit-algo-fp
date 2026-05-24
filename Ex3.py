import heapq
import networkx as nx
import matplotlib.pyplot as plt

def dijkstra(graph, start):
    # Ініціалізація відстаней та множини невідвіданих вершин
    distances = {vertex: float('infinity') for vertex in graph}
    
    distances[start] = 0
    
    heap = [(0, start)]  # Мін-heap для зберігання вершин за відстанню

    while heap:
        current_distance, current_vertex = heapq.heappop(heap)

        
        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight

            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap, (distance, neighbor))

    return distances

graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}
G = nx.Graph()
for vertex, neighbors in graph.items():
    for neighbor, weight in neighbors.items():
        G.add_edge(vertex, neighbor, weight=weight)
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_size=16, font_weight='bold')
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
plt.title("Граф для алгоритму Дейкстри")
plt.axis('off')


# Виклик функції для вершини B
start_vertex = input("Введіть початкову вершину (A, B, C, D): ")
print(dijkstra(graph, start_vertex))
plt.show()