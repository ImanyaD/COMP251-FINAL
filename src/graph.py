from heap import MinHeap
class Graph:
    def __init__(self):
        self.adj_list = {}

    def add_node(self, node):
        if node not in self.adj_list:
            self.adj_list[node] = []

    def add_edge(self, source, destination, weight):
        if source not in self.adj_list:
            self.adj_list[source] = []

        if destination not in self.adj_list:
            self.adj_list[destination] = []

        self.adj_list[source].append((destination, weight))

    def build_graph(self, nodes, edges):
        for node in nodes:
            self.add_node(node)

        for source, destination, weight in edges:
            self.add_edge(source, destination, weight)

    def get_number_of_nodes(self):
        return len(self.adj_list)

    def get_number_of_edges(self):
        count = 0

        for node in self.adj_list:
            count += len(self.adj_list[node])

        return count

    def display_graph(self):
        for node in self.adj_list:
            print(node, "->", self.adj_list[node])

    def display_summary(self):
        print("Network Summary")
        print("Nodes:", self.get_number_of_nodes())
        print("Edges:", self.get_number_of_edges())

    def dijkstra(self, start, end):
        distances = {}
        previous = {}
        visited = set()

        for node in self.adj_list:
            distances[node] = float("inf")
            previous[node] = None

        distances[start] = 0

        heap = MinHeap()
        heap.insert((0, start))

        while not heap.is_empty():
            current_distance, current_node = heap.extract_min()

            if current_node in visited:
                continue

            visited.add(current_node)

            if current_node == end:
                break

            for neighbor, weight in self.adj_list[current_node]:
                new_distance = current_distance + weight

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current_node
                    heap.insert((new_distance, neighbor))

        path = []
        current = end

        if distances[end] == float("inf"):
            return None, float("inf")

        while current is not None:
            path.append(current)
            current = previous[current]

        path.reverse()

        return path, distances[end]  
    
    def detect_cycle(self):
        color = {}

        for node in self.adj_list:
            color[node] = "WHITE"

        for node in self.adj_list:
            if color[node] == "WHITE":
                if self.dfs_cycle(node, color):
                    return True

        return False

    def dfs_cycle(self, node, color):
        color[node] = "GRAY"

        for neighbor, weight in self.adj_list[node]:
            if color[neighbor] == "GRAY":
                return True

            if color[neighbor] == "WHITE":
                if self.dfs_cycle(neighbor, color):
                    return True

        color[node] = "BLACK"
        return False