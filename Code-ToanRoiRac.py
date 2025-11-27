import networkx as nx
import matplotlib.pyplot as plt

# Dữ liệu mạng lưới giao thông (Đỉnh Xuất, Đỉnh Đích, Trọng số/Chi phí)
edge_list = [
    (1, 2, 4), (1, 3, 1), (2, 3, 3), (2, 4, 5), (3, 2, -2), (3, 4, 3), 
    (4, 5, 1), (4, 6, 7), (5, 6, 6), (5, 7, -3), (6, 8, 2), (7, 8, 3),
    (7, 9, 2), (8, 10, 4), (9, 10, 1), (9, 11, 2), (10, 11, 5), (10, 12, 3),
    (12, 13, 6), (13, 14, -1), (14, 15, 4), (15, 16, 2), (16, 17, 5), 
    (17, 18, 3), (18, 19, 6), (19, 20, 1), (20, 1, -2) 
]

START_NODE = 1  # Điểm xuất phát
END_NODE = 20   # Điểm đích

# Tạo đồ thị (Graph) sử dụng NetworkX
G = nx.DiGraph()

# Thêm các cạnh vào đồ thị
for u, v, weight in edge_list:
    G.add_edge(u, v, weight=weight)

# Vẽ đồ thị
plt.figure(figsize=(12, 8))
pos = nx.spring_layout(G)  # Vị trí của các đỉnh trên đồ thị

# Vẽ các đỉnh và các cạnh có trọng số
nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=2000, font_size=12, font_weight='bold', edge_color='gray', width=2)

# Hiển thị trọng số của các cạnh
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

# Hiển thị đồ thị
plt.title("Đồ thị mạng lưới giao thông (Network Graph)")
plt.show()

# Hàm Bellman-Ford đã có sẵn từ câu hỏi trước
def bellman_ford(edges, num_nodes, start_node):
    """Thực hiện Bellman-Ford và kiểm tra chu trình âm."""
    INF = float('inf')
    distances = {i: INF for i in range(1, num_nodes + 1)}
    distances[start_node] = 0
    predecessors = {i: None for i in range(1, num_nodes + 1)}

    # Lặp V-1 lần (Tối đa)
    for _ in range(1, num_nodes):
        updated = False
        for u, v, weight in edges:
            if distances[u] != INF and distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight
                predecessors[v] = u
                updated = True
        
        # Tối ưu hóa (Yêu cầu 4): Early Exit
        if not updated:
             break

    # Kiểm tra chu trình âm (Yêu cầu 3)
    has_negative_cycle = False
    for u, v, weight in edges:
        if distances[u] != INF and distances[u] + weight < distances[v]:
            has_negative_cycle = True
            break
            
    return has_negative_cycle, distances, predecessors

def reconstruct_path(predecessors, start_node, end_node):
    """Tái tạo lộ trình từ bản đồ tiền nhiệm."""
    path = []
    current = end_node
    while current is not None:
        path.append(current)
        if current == start_node:
            break
        current = predecessors.get(current)

    if path and path[-1] == start_node:
        return path[::-1] # Lộ trình tối ưu (Yêu cầu đầu ra 1)
    else:
        return None

# --- PHẦN THỰC THI CHÍNH & HIỂN THỊ KẾT QUẢ ---

if __name__ == '__main__':
    # Chạy thuật toán Bellman-Ford
    has_neg_cycle, shortest_distances, predecessors_map = bellman_ford(edge_list, NUM_NODES, START_NODE)
    optimal_path = reconstruct_path(predecessors_map, START_NODE, END_NODE)

    print("=" * 70)
    print("              KẾT QUẢ TỐI ƯU HÓA MẠNG LƯỚI VẬN TẢI (BELLMAN-FORD)")
    print(f"Tham số: Đỉnh Xuất Phát = {START_NODE}, Đỉnh Đích = {END_NODE}")
    print(f"Tham số Đồ thị: V = {NUM_NODES}, E = {NUM_EDGES}")
    print("=" * 70)

    # Hiển thị Cảnh báo chu trình âm (Yêu cầu đầu ra 3)
    if has_neg_cycle:
        print("❌ CẢNH BÁO: Đồ thị chứa **CHU TRÌNH ÂM**. Không có đường đi ngắn nhất hợp lệ.")
    else:
        print("✅ Đồ thị **KHÔNG** chứa chu trình âm.")
        
        if optimal_path:
            total_weight = shortest_distances.get(END_NODE)
            
            print("\n--- KẾT QUẢ ĐƯỜNG ĐI NGẮN NHẤT ---")
            print(f"1. Lộ trình Tối ưu: {' -> '.join(map(str, optimal_path))} (Yêu cầu 1)")
            print(f"2. Tổng Trọng số: **{total_weight}** (Yêu cầu 2)")
            print("-" * 35)
        else:
            print("\nKhông tìm thấy đường đi từ điểm xuất phát đến điểm đích.")
