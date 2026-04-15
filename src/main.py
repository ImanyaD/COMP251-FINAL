from utils import load_network_file
from graph import Graph
from heap import MaxHeap
from hashmap import HashMap
from trie import Trie


def build_depot_map(nodes):
    depot_map = HashMap()

    for node in nodes:
        depot_map.insert(node, {
            "location": node,
            "capacity": 100,
            "active": True
        })

    return depot_map


def build_package_heap(packages):
    package_heap = MaxHeap()

    for package in packages:
        package_heap.insert(package)

    return package_heap


def build_trie(nodes):
    trie = Trie()

    for node in nodes:
        trie.insert(node)

    return trie


def display_menu():
    print("\nSmart Network Logistics Engine")
    print("1. Display Network Summary")
    print("2. Find Shortest Path")
    print("3. Detect Cycles")
    print("4. Dispatch Highest-Priority Package")
    print("5. Search Depot by Name")
    print("6. Autocomplete Depot Name")
    print("7. Exit")


def main():
    nodes, edges, packages = load_network_file("data/network.txt")

    graph = Graph()
    graph.build_graph(nodes, edges)

    depot_map = build_depot_map(nodes)
    package_heap = build_package_heap(packages)
    trie = build_trie(nodes)

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nNetwork Summary")
            graph.display_summary()

            print("\nGraph")
            graph.display_graph()

        elif choice == "2":
            start = input("Enter start node: ")
            end = input("Enter destination node: ")

            if start not in graph.adj_list or end not in graph.adj_list:
                print("Invalid node name")
            else:
                path, cost = graph.dijkstra(start, end)

                print("\nShortest Path")
                if path is None:
                    print("No path found")
                else:
                    print("Path:", " -> ".join(path))
                    print("Total Cost:", cost)

        elif choice == "3":
            print("\nCycle Check")
            if graph.detect_cycle():
                print("Cycle detected in the graph")
            else:
                print("No cycle detected")

        elif choice == "4":
            print("\nHighest-Priority Package")
            package = package_heap.extract_max()

            if package is None:
                print("No packages left to dispatch")
            else:
                print("Dispatched Package:", package)

        elif choice == "5":
            name = input("Enter depot name to search: ")
            result = depot_map.search(name)

            print("\nDepot Search Result")
            if result is None:
                print("Depot not found")
            else:
                print(result)

        elif choice == "6":
            prefix = input("Enter prefix: ")
            matches = trie.search_prefix(prefix)

            print("\nAutocomplete Results")
            if len(matches) == 0:
                print("No matching depot names")
            else:
                for match in matches:
                    print(match)

        elif choice == "7":
            print("Exiting program")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()