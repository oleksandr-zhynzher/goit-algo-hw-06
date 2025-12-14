import networkx as nx
import heapq
from task1 import create_transport_network
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from task2 import bfs_path, calculate_path_cost


def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph.nodes()}
    distances[start] = 0
    previous = {node: None for node in graph.nodes()}
    visited = set()
    
    priority_queue = [(0, start)]
    
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        
        if current_node in visited:
            continue
        
        visited.add(current_node)
        
        for neighbor in graph.neighbors(current_node):
            if neighbor in visited:
                continue
            
            edge_data = graph.get_edge_data(current_node, neighbor)
            edge_weight = edge_data.get('weight', 1)
            
            distance = current_distance + edge_weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))
    
    return distances, previous


def reconstruct_path(previous, start, end):
    if previous[end] is None and end != start:
        return None
    
    path = []
    current = end
    
    while current is not None:
        path.append(current)
        current = previous[current]
    
    path.reverse()
    return path if path[0] == start else None


def dijkstra_path(graph, start, end):
    if start == end:
        return [start], 0
    
    distances, previous = dijkstra(graph, start)
    
    if distances[end] == float('inf'):
        return None, float('inf')
    
    path = reconstruct_path(previous, start, end)
    return path, distances[end]


def find_all_shortest_paths(graph):
    nodes = list(graph.nodes())
    all_paths = {}
    
    for i, start in enumerate(nodes):
        distances, previous = dijkstra(graph, start)
        
        for end in nodes:
            if start != end:
                path = reconstruct_path(previous, start, end)
                if path:
                    all_paths[(start, end)] = {
                        'path': path,
                        'distance': distances[end],
                        'cost': distances[end]
                    }
        
    return all_paths


def compare_algorithms(graph, start, end):
    
    
    bfs_result = bfs_path(graph, start, end)
    dijkstra_result, dijkstra_cost = dijkstra_path(graph, start, end)
    
    if not bfs_result:
        print(f"BFS не знайшов шлях")
        return
    
    if not dijkstra_result:
        print(f"Дейкстра не знайшов шлях")
        return
    
    bfs_cost = calculate_path_cost(graph, bfs_result)
    
    print(f"\nBFS (Breadth-First Search):")
    print(f"   Шлях: {' → '.join(bfs_result)}")
    print(f"   Кількість ребер: {len(bfs_result) - 1}")
    print(f"   Вартість: {bfs_cost}")
    
    print(f"\nДейкстра (Dijkstra's Algorithm):")
    print(f"   Шлях: {' → '.join(dijkstra_result)}")
    print(f"   Кількість ребер: {len(dijkstra_result) - 1}")
    print(f"   Вартість: {dijkstra_cost}")
    
    print(f"\nПовінняння:")
    if bfs_result == dijkstra_result:
        print(f"   Обидва алгоритми знайшли однаковий шлях")
    else:
        print(f"   Алгоритми знайшли різні шляхи")
        print(f"   Різниця в кількості ребер: {abs(len(bfs_result) - len(dijkstra_result))}")
        print(f"   Різниця в вартості: {abs(bfs_cost - dijkstra_cost)}")
    
    if bfs_cost > dijkstra_cost:
        print(f"\n   Дейкстра знайшов дешевший шлях!")
        print(f"      BFS мінімізує кількість пересадок, але не вартість")
    elif bfs_cost == dijkstra_cost:
        print(f"\n   Обидва алгоритми знайшли шляхи з однаковою вартістю")
    else:
        print(f"\n   BFS знайшов дешевший шлях (рідкісний випадок)")


def display_shortest_paths_summary(all_paths):
    print(f"\nСтатистика найкоротших шляхів")
    
    if not all_paths:
        print("Шляхи не знайдено")
        return
    
    costs = [info['cost'] for info in all_paths.values()]
    edge_counts = [len(info['path']) - 1 for info in all_paths.values()]
    
    print(f"\nЗагальна статистика:")
    print(f"   Всього знайдено шляхів: {len(all_paths)}")
    print(f"   Мінімальна вартість: {min(costs)}")
    print(f"   Максимальна вартість: {max(costs)}")
    print(f"   Середня вартість: {sum(costs) / len(costs):.2f}")
    print(f"   Мінімальна кількість ребер: {min(edge_counts)}")
    print(f"   Максимальна кількість ребер: {max(edge_counts)}")
    print(f"   Середня кількість ребер: {sum(edge_counts) / len(edge_counts):.2f}")
    
    print(f"\nТоп-5 найкоротших шляхів за вартістю:")
    sorted_by_cost = sorted(all_paths.items(), key=lambda x: x[1]['cost'])[:5]
    for i, ((start, end), info) in enumerate(sorted_by_cost, 1):
        print(f"   {i}. {start} → {end}: вартість {info['cost']}, "
              f"{len(info['path']) - 1} ребер")
        print(f"      Шлях: {' → '.join(info['path'])}")
    
    print(f"\nТоп-5 найдовших шляхів за вартістю:")
    sorted_by_cost_desc = sorted(all_paths.items(), key=lambda x: x[1]['cost'], reverse=True)[:5]
    for i, ((start, end), info) in enumerate(sorted_by_cost_desc, 1):
        print(f"   {i}. {start} → {end}: вартість {info['cost']}, "
              f"{len(info['path']) - 1} ребер")
        print(f"      Шлях: {' → '.join(info['path'])}")


def visualize_dijkstra_path(graph, path, start, end):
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
    
    if path:
        path_edges = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
        nx.draw_networkx_edges(graph, pos, edgelist=path_edges, 
                              edge_color='red', width=4, alpha=0.9, 
                              label='Найкоротший шлях (Дейкстра)')
    
    all_nodes = set(graph.nodes())
    path_nodes = set(path) if path else set()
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
    
    path_cost = sum(graph.get_edge_data(path[i], path[i + 1]).get('weight', 1) 
                   for i in range(len(path) - 1)) if path and len(path) > 1 else 0
    
    plt.title(f'Найкоротший шлях (Дейкстра): {start} → {end}\nВартість: {path_cost}', 
             fontsize=16, fontweight='bold', pad=20)
    plt.legend(loc='upper right', fontsize=10)
    plt.axis('off')
    plt.tight_layout()
    
    filename = f'dijkstra_path_{start}_{end}.png'.replace(' ', '_')
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()


def main():
    G = create_transport_network()
    
    test_cases = [
        ('Вокзал', 'Аеропорт'),
        ('Північна', 'Молодіжна'),
        ('Східна', 'Стадіон'),
        ('Центральна', 'Театральна')
    ]
    
    for start, end in test_cases:
        compare_algorithms(G, start, end)
        path, cost = dijkstra_path(G, start, end)
        if path:
            visualize_dijkstra_path(G, path, start, end)
    
    all_paths = find_all_shortest_paths(G)
    
    display_shortest_paths_summary(all_paths)
    
if __name__ == "__main__":
    main()
