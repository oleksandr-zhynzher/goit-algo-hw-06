import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter

def create_transport_network():
    G = nx.Graph()
    
    metro_line1 = ['Центральна', 'Університет', 'Театральна', 'Площа Перемоги', 
                   'Заводська', 'Парк', 'Стадіон', 'Аеропорт']
    
    metro_line2 = ['Вокзал', 'Музей', 'Театральна', 'Ринок', 
                   'Школа', 'Бібліотека', 'Молодіжна']
    
    bus_stops = ['Північна', 'Східна', 'Південна', 'Західна', 
                 'Центральна', 'Університет', 'Парк', 'Стадіон']
    
    for i in range(len(metro_line1) - 1):
        G.add_edge(metro_line1[i], metro_line1[i + 1], 
                   type='metro', line=1, weight=2)
    
    for i in range(len(metro_line2) - 1):
        G.add_edge(metro_line2[i], metro_line2[i + 1], 
                   type='metro', line=2, weight=2)
    
    bus_route1 = ['Північна', 'Центральна', 'Університет', 'Парк']
    bus_route2 = ['Східна', 'Центральна', 'Південна']
    bus_route3 = ['Західна', 'Університет', 'Парк', 'Стадіон']
    
    for i in range(len(bus_route1) - 1):
        G.add_edge(bus_route1[i], bus_route1[i + 1], 
                   type='bus', route=1, weight=3)
    
    for i in range(len(bus_route2) - 1):
        G.add_edge(bus_route2[i], bus_route2[i + 1], 
                   type='bus', route=2, weight=3)
    
    for i in range(len(bus_route3) - 1):
        G.add_edge(bus_route3[i], bus_route3[i + 1], 
                   type='bus', route=3, weight=3)
    
    G.add_edge('Вокзал', 'Центральна', type='transfer', weight=1)
    G.add_edge('Музей', 'Університет', type='transfer', weight=1)
    G.add_edge('Ринок', 'Площа Перемоги', type='transfer', weight=1)
    
    return G


def visualize_graph(G):
    plt.figure(figsize=(14, 10))
    
    metro_edges = [(u, v) for u, v, d in G.edges(data=True) if d.get('type') == 'metro']
    bus_edges = [(u, v) for u, v, d in G.edges(data=True) if d.get('type') == 'bus']
    transfer_edges = [(u, v) for u, v, d in G.edges(data=True) if d.get('type') == 'transfer']
    
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    nx.draw_networkx_edges(G, pos, edgelist=metro_edges, 
                           edge_color='blue', width=2.5, alpha=0.7, label='Метро')
    nx.draw_networkx_edges(G, pos, edgelist=bus_edges, 
                           edge_color='green', width=2, alpha=0.7, label='Автобус')
    nx.draw_networkx_edges(G, pos, edgelist=transfer_edges, 
                           edge_color='red', width=1.5, alpha=0.7, label='Пересадка')
    
    nx.draw_networkx_nodes(G, pos, node_color='lightblue', 
                          node_size=1000, alpha=0.9)
    
    nx.draw_networkx_labels(G, pos, font_size=8, font_weight='bold')
    
    plt.title('Транспортна мережа міста', fontsize=16, fontweight='bold', pad=20)
    plt.legend(loc='upper right', fontsize=10)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('transport_network.png', dpi=300, bbox_inches='tight')
    print("Граф збережено у файл 'transport_network.png'")
    plt.show()


def analyze_graph(G):
    print("Аналіз транспортної мережі")

    print(f"\n1. Основні характеристики:")
    print(f"   Кількість вершин (станцій/зупинок): {G.number_of_nodes()}")
    print(f"   Кількість ребер (зв'язків): {G.number_of_edges()}")
    print(f"   Щільність графа: {nx.density(G):.4f}")
    
    is_connected = nx.is_connected(G)
    print(f"   Граф є зв'язним: {'Так' if is_connected else 'Ні'}")
    
    if not is_connected:
        components = list(nx.connected_components(G))
        print(f"   Кількість компонент зв'язності: {len(components)}")
    
    print(f"\n2. Ступінь вершин (кількість зв'язків):")
    degrees = dict(G.degree())
    sorted_degrees = sorted(degrees.items(), key=lambda x: x[1], reverse=True)
    
    print(f"   Найбільша ступінь: {max(degrees.values())}")
    print(f"   Найменша ступінь: {min(degrees.values())}")
    print(f"   Середня ступінь: {sum(degrees.values()) / len(degrees):.2f}")
    
    print(f"\n   Топ-5 вершин за ступенем:")
    for i, (node, degree) in enumerate(sorted_degrees[:5], 1):
        print(f"   {i}. {node}: {degree} зв'язків")
    
    print(f"\n3. Центральність вершин:")
    
    degree_centrality = nx.degree_centrality(G)
    top_degree = sorted(degree_centrality.items(), 
                       key=lambda x: x[1], reverse=True)[:3]
    print(f"   Топ-3 за ступеневою центральністю:")
    for node, centrality in top_degree:
        print(f"   - {node}: {centrality:.4f}")
    
    betweenness = nx.betweenness_centrality(G)
    top_betweenness = sorted(betweenness.items(), 
                            key=lambda x: x[1], reverse=True)[:3]
    print(f"\n   Топ-3 за центральністю за посередництвом:")
    for node, centrality in top_betweenness:
        print(f"   - {node}: {centrality:.4f}")
    
    closeness = nx.closeness_centrality(G)
    top_closeness = sorted(closeness.items(), 
                          key=lambda x: x[1], reverse=True)[:3]
    print(f"\n   Топ-3 за центральністю за близькістю:")
    for node, centrality in top_closeness:
        print(f"   - {node}: {centrality:.4f}")
    
    if is_connected:
        print(f"\n4. ГЕОМЕТРИЧНІ ХАРАКТЕРИСТИКИ:")
        diameter = nx.diameter(G)
        radius = nx.radius(G)
        print(f"   Діаметр графа: {diameter}")
        print(f"   Радіус графа: {radius}")
        
        center = nx.center(G)
        print(f"   Центр графа: {center}")
    
    print(f"\n5. Статистика за типами зв'язків:")
    edge_types = [d.get('type', 'unknown') for _, _, d in G.edges(data=True)]
    type_counts = Counter(edge_types)
    
    for edge_type, count in type_counts.items():
        print(f"   {edge_type.capitalize()}: {count} зв'язків")
    
    if is_connected:
        avg_path_length = nx.average_shortest_path_length(G)
        print(f"\n6. СЕРЕДНЯ ДОВЖИНА ШЛЯХУ:")
        print(f"   Середня довжина найкоротшого шляху між усіма парами вершин: {avg_path_length:.2f}")
    
    print("\n" + "=" * 80)


G = create_transport_network()
visualize_graph(G)
analyze_graph(G)


