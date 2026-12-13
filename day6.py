import networkx as nx

def possiblePoints(grid, distances, knownPoints, target):
    points = []
    for x, y, id in knownPoints:
        if len(points) == 0:
            d1 = distances[id][target]
            for i in range(0, d1):
                points.append((
                    x + i, y + d1 - i
                ))
                points.append((
                    x + d1 - i, y - i
                ))
                points.append((
                    x - i, y - d1 + i
                ))
                points.append((
                    x - d1 + i, y + i
                ))
        else:
            points_aux = []
            for tx, ty in points:
                d = abs(x - tx) + abs(y - ty)
                if d == distances[id][target]:
                    points_aux.append((tx, ty))

            points = points_aux.copy()
    
    return points

def number6():
    dataFile = open("data/day6.txt", "r")

    grid = nx.Graph()

    for s_line in dataFile:
        s_line = s_line.replace("\n", "")
        l_line = s_line.split("-")
        s_orig = l_line[0]
        l_dest = l_line[1].split(",")

        grid.add_node(s_orig)
        for id in l_dest:
            grid.add_node(id)
            grid.add_edge(s_orig, id)

    nx_center = nx.center(grid)

    print("Day 6 part 1 result is " + str(nx_center[0]))

    # Part 2

    p1 = (47, 30, "1")
    p2 = (29, 59, "2")
    p3 = (56, 35, "3")
    
    endPoint = "2026"

    distances = dict(nx.all_pairs_shortest_path_length(grid))

    coord = dict()
    pointsOk = [p1, p2, p3]
    for node in grid.nodes:
        res = possiblePoints(grid, distances, pointsOk, node)
        if len(res) == 1:
            px, py = res[0]
            pointsOk.append((px, py, node))
        coord[node] = res

    print("Day 6 part 2, result is " + str(coord[endPoint][0]))


number6()

