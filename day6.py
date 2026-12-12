import networkx as nx

def number6_1():
    dataFile = open("data/day6.txt", "r")

    grid = nx.Graph()

    l_vertex = []
    l_edges = []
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

number6_1()

        
        