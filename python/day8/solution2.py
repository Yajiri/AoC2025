from pathlib import Path


def last_junction_boxes(file):
    points = []

    with open(file, "r") as f:
        for line in f:
            line = line.strip()

            if line:
                points.append(tuple(map(int, line.split(","))))

    def dist2(a, b):
        dx = a[0] - b[0]
        dy = a[1] - b[1]
        dz = a[2] - b[2]

        return dx * dx + dy * dy + dz * dz

    pairs = []

    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = dist2(points[i], points[j])
            pairs.append((d, i, j))

    #Sort all possible connections by distance
    pairs.sort()

    #Each point starts in its own component
    parent = list(range(len(points)))
    size = [1] * len(points)
    components = len(points)

    #Find which component a point belongs to
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  #path compression
            x = parent[x]
        return x

    #Merge two components if they are different. Moving from each point being 1 component to the junctions being components
    def union(a, b):
        ra = find(a)
        rb = find(b)

        if ra == rb:
            return False

        #Union by size (smaller tree joins larger one)
        if size[ra] < size[rb]:
            ra, rb = rb, ra

        parent[rb] = ra
        size[ra] += size[rb]

        return True

    #Process edges from shortest to longest
    for d, a, b in pairs:

        #Only connect if they are in different circuits
        if union(a, b):
            components -= 1

            #When only one circuit remains, this is the final connection
            if components == 1:
                x1 = points[a][0]
                x2 = points[b][0]

                print("Last connection:")
                print(points[a], points[b])

                return x1 * x2


if __name__ == "__main__":
    file = Path(__file__).parent / ".." / "inputs" / "input8.txt"

    print(
        "The amount of boxes * circuits * largest circuit is:",
        last_junction_boxes(file)
    )