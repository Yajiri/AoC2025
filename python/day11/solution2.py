from pathlib import Path
from functools import cache

class Node:
    def __init__(self, name, parent=None):
        self.name = name
        self.parent = parent
        self.children = []

def exists_in_parents(current, target):
    while current is not None:
        if current.name == target:
            return True
        current = current.parent
    return False

def search(current, graph):
    moves = graph.get(current.name)
    if moves is None:
        return
    for move in moves:
        if exists_in_parents(current, move):
            continue
        child = Node(move, current)
        current.children.append(child)
        search(child, graph)

def print_tree(node, depth):
    print(" " * depth + node.name)
    for child in node.children:
        print_tree(child, depth + 1)

def count_paths(graph):
    #This speeds it all up, by not exploring everything separately but instead only doing it once
    @cache
    def search(node, has_dac=False, has_fft=False):
        if node == "dac":
            has_dac = True
        if node == "fft":
            has_fft = True
        if node == "out":
            return 1 if has_dac and has_fft else 0
    
        paths = 0
        for move in graph.get(node, []):
            paths += search(move, has_dac, has_fft)
        return paths
    return search("svr")

def main_2(file):
    grid = []

    with open(file, "r") as f:
        for line in f:
            grid.append(line.strip())

    start_point = "svr"
    root = Node(start_point)

    graph = {}

    for line in grid:
        parts = line.split(":")
        if len(parts) != 2:
                    print("Invalid line: ", line)
                    continue
        from_node = parts[0]

        moves = []
        for move in parts[1].split():
            moves.append(move)
        graph[from_node] = moves
    #print_tree(root, 0)
    return count_paths(graph)

if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input11.txt"
    print(main_2(file))