def load_network_file(file_path):
    nodes = []
    edges = []
    packages = []

    current_section = ""

    file = open(file_path, "r")

    for line in file:
        line = line.strip()

        if line == "":
            continue

        if line == "NODES":
            current_section = "NODES"
            continue

        elif line == "EDGES":
            current_section = "EDGES"
            continue

        elif line == "PACKAGES":
            current_section = "PACKAGES"
            continue

        if current_section == "NODES":
            parts = line.split()
            for node in parts:
                nodes.append(node)

        elif current_section == "EDGES":
            parts = line.split()
            source = parts[0]
            destination = parts[1]
            weight = int(parts[2])
            edges.append((source, destination, weight))

        elif current_section == "PACKAGES":
            parts = line.split()
            package_id = parts[0]
            priority = int(parts[1])
            destination = parts[2]
            weight_kg = float(parts[3])
            packages.append((package_id, priority, destination, weight_kg))

    file.close()

    return nodes, edges, packages