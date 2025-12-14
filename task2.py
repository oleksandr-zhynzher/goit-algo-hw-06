import networkx as nx
from collections import deque
from task1 import create_transport_network
import matplotlib
import matplotlib.pyplot as plt


def dfs_path(graph, start, end, path=None, visited=None):
    if path is None:
        path = []
    if visited is None:
        visited = set()
    
    path = path + [start]
    visited.add(start)
    
    if start == end:
        return path
    
    neighbors = sorted(list(graph.neighbors(start)))
    
    for neighbor in neighbors:
        if neighbor not in visited:
            result = dfs_path(graph, neighbor, end, path, visited)
            if result:
                return result
    
    return None


def bfs_path(graph, start, end):
    if start == end:
        return [start]
    
    queue = deque([(start, [start])])
    visited = {start}
    
    while queue:
        current, path = queue.popleft()
        
        neighbors = sorted(list(graph.neighbors(current)))
        
        for neighbor in neighbors:
            if neighbor == end:
                return path + [neighbor]
            
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    
    return None


def calculate_path_cost(graph, path):
    if not path or len(path) < 2:
        return 0
    
    total_cost = 0
    for i in range(len(path) - 1):
        edge_data = graph.get_edge_data(path[i], path[i + 1])
        if edge_data:
            total_cost += edge_data.get('weight', 1)
    
    return total_cost


def compare_paths(graph, start, end):
    print(f"Пошук шляху: {start} → {end}")
    
    dfs_result = dfs_path(graph, start, end)
    bfs_result = bfs_path(graph, start, end)
    
    if not dfs_result:
        print(f"\n   DFS не знайшов шлях між {start} та {end}")
        return
    
    if not bfs_result:
        print(f"\n   BFS не знайшов шлях між {start} та {end}")
        return
    
    dfs_cost = calculate_path_cost(graph, dfs_result)
    bfs_cost = calculate_path_cost(graph, bfs_result)
    
    print(f"\nDFS (Depth-First Search):")
    print(f"   Шлях: {' → '.join(dfs_result)}")
    print(f"   Довжина шляху: {len(dfs_result) - 1} ребер")
    print(f"   Вартість шляху: {dfs_cost}")
    
    print(f"\nBFS (Breadth-First Search):")
    print(f"   Шлях: {' → '.join(bfs_result)}")
    print(f"   Довжина шляху: {len(bfs_result) - 1} ребер")
    print(f"   Вартість шляху: {bfs_cost}")
    
    print(f"\nПовінняння:")
    if dfs_result == bfs_result:
        print(f"   Обидва алгоритми знайшли однаковий шлях")
    else:
        print(f"   Алгоритми знайшли різні шляхи")
        print(f"   Різниця в довжині: {abs(len(dfs_result) - len(bfs_result))} ребер")
        print(f"   Різниця в вартості: {abs(dfs_cost - bfs_cost)}")
    
    if len(dfs_result) > len(bfs_result):
        print(f"\n   BFS знайшов коротший шлях (це завжди так для незважених графів)")
    elif len(dfs_result) < len(bfs_result):
        print(f"\n   DFS знайшов коротший шлях (рідкісний випадок)")
    else:
        print(f"\n   Обидва алгоритми знайшли шляхи однакової довжини")
    
    return dfs_result, bfs_result


def visualize_paths(graph, dfs_path, bfs_path, start, end):
    matplotlib.use('Agg')
    
    plt.figure(figsize=(16, 10))
    
    metro_edges = [(u, v) for u, v, d in graph.edges(data=True) if d.get('type') == 'metro']
    bus_edges = [(u, v) for u, v, d in graph.edges(data=True) if d.get('type') == 'bus']
    transfer_edges = [(u, v) for u, v, d in graph.edges(data=True) if d.get('type') == 'transfer']
    
    pos = nx.spring_layout(graph, k=2, iterations=50, seed=42)
    
    nx.draw_networkx_edges(graph, pos, edgelist=metro_edges, 
                          edge_color='lightblue', width=1.5, alpha=0.3, label='Метро')
    nx.draw_networkx_edges(graph, pos, edgelist=bus_edges, 
                          edge_color='lightgreen', width=1.5, alpha=0.3, label='Автобус')
    nx.draw_networkx_edges(graph, pos, edgelist=transfer_edges, 
                          edge_color='lightcoral', width=1.5, alpha=0.3, label='Пересадка')
    
    if dfs_path:
        dfs_edges = [(dfs_path[i], dfs_path[i + 1]) for i in range(len(dfs_path) - 1)]
        nx.draw_networkx_edges(graph, pos, edgelist=dfs_edges, 
                              edge_color='red', width=3, alpha=0.8, 
                              style='dashed', label='DFS шлях')
    
    if bfs_path:
        bfs_edges = [(bfs_path[i], bfs_path[i + 1]) for i in range(len(bfs_path) - 1)]
        nx.draw_networkx_edges(graph, pos, edgelist=bfs_edges, 
                              edge_color='blue', width=3, alpha=0.8, 
                              style='dotted', label='BFS шлях')
    
    all_nodes = set(graph.nodes())
    path_nodes = set(dfs_path + bfs_path) if dfs_path and bfs_path else set()
    other_nodes = all_nodes - path_nodes
    
    if path_nodes:
        nx.draw_networkx_nodes(graph, pos, nodelist=list(path_nodes), 
                              node_color='yellow', node_size=1200, alpha=0.9)
    
    if other_nodes:
        nx.draw_networkx_nodes(graph, pos, nodelist=list(other_nodes), 
                              node_color='lightgray', node_size=800, alpha=0.5)
    
    start_end_nodes = [start, end]
    nx.draw_networkx_nodes(graph, pos, nodelist=start_end_nodes, 
                          node_color='green', node_size=1500, alpha=1.0)
    
    nx.draw_networkx_labels(graph, pos, font_size=8, font_weight='bold')
    
    plt.title(f'Порівняння шляхів DFS та BFS: {start} → {end}', 
             fontsize=16, fontweight='bold', pad=20)
    plt.legend(loc='upper right', fontsize=10)
    plt.axis('off')
    plt.tight_layout()
    
    filename = f'paths_comparison_{start}_{end}.png'.replace(' ', '_')
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()


def main():
    print("Повінняння алгоритмів DFS та BFS")
    
    G = create_transport_network()
    
    print(f"\nДоступні вершини в графі:")
    nodes = sorted(list(G.nodes()))
    for i, node in enumerate(nodes, 1):
        print(f"   {i:2d}. {node}")
    
    test_cases = [
        ('Вокзал', 'Аеропорт'),
        ('Північна', 'Молодіжна'),
        ('Східна', 'Стадіон'),
        ('Центральна', 'Театральна')
    ]
    
    print("Тестування на різних маршрутах")
    
    all_results = []
    
    for start, end in test_cases:
        dfs_result, bfs_result = compare_paths(G, start, end)
        if dfs_result and bfs_result:
            all_results.append((start, end, dfs_result, bfs_result))
    
    print("Візуалізація першого тестового випадку")
    
    if all_results:
        start, end, dfs_path_result, bfs_path_result = all_results[0]
        visualize_paths(G, dfs_path_result, bfs_path_result, start, end)
    
if __name__ == "__main__":
    main()
