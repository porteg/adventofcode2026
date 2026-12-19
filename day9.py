OBSTRUCTION = "#"
DAMAGED = "."
VERTICAL = "|"
HORIZONTAL = "-"
F = "F"
SEVEN = "7"
L = "L"
J = "J"
OUT = ""

def getValue(grid, row, col):
    res = OUT
    if row in range(0, len(grid)) and col in range(0, len(grid[0])):
        res = grid[row][col]
        
    return res

def timeToPrint(grid):
    bases = dict()
    bases[VERTICAL] = 2
    bases[HORIZONTAL] = 3
    bases[F] = 5
    bases[SEVEN] = 7
    bases[L] = 11
    bases[J] = 13
    
    total = 0
    for row in range(0, len(grid)):
        for col in range(0, len(grid[row])):
            if grid[row][col] not in [DAMAGED, OBSTRUCTION]:
                position_factor = 1 + row + col * 1000
                print_time = bases[grid[row][col]] * position_factor
                total += print_time
    
    return total

def number9_1():
    dataFile = open("data/day9.txt", "r")
    
    grid = []
    for s_line in dataFile:
        s_line = s_line.replace("\n", "")
        grid.append(list(s_line))
        
    restored = -1
    while restored != 0:
        restored = 0
        for row in range(0, len(grid)):
            for col in range(0,len(grid[row])):
                if grid[row][col] == DAMAGED:
                    top = getValue(grid, row - 1, col)
                    bottom = getValue(grid, row + 1, col)
                    left = getValue(grid, row, col - 1)
                    right = getValue(grid, row, col + 1)
                              
                    posibilities = []          
                    # VERTICAL
                    if (
                        (top in [VERTICAL, F, SEVEN] and bottom in [VERTICAL, L, J]) or # OBVIOUS OPTION TO JOIN NEIGHBORS
                        (left in [VERTICAL, J, SEVEN, OBSTRUCTION, OUT] and right in [VERTICAL, F, L, OBSTRUCTION, OUT]) # CLOSED CHANNEL 
                    ):
                        posibilities.append(VERTICAL)
                    # HORIZONTAL
                    if (
                        (left in [HORIZONTAL, L, F] and right in [HORIZONTAL, SEVEN, J]) or # OBVIOUS OPTION TO JOIN NEIGBORS
                        (top in [HORIZONTAL, L, J, OBSTRUCTION, OUT] and bottom in [HORIZONTAL, F, SEVEN, OBSTRUCTION, OUT]) # CLOSED CHANNEL
                    ):
                        posibilities.append(HORIZONTAL)
                    # F
                    if(
                        # (top == OUT and left == OUT) or # GRID CORNER
                        (bottom in [VERTICAL, L, J] and right in [HORIZONTAL, J, SEVEN]) or # OBVIOUS OPTION TO JOIN NEIGHBORS
                        (top in [L, J, HORIZONTAL, OBSTRUCTION, OUT] and (left in [J, SEVEN, VERTICAL, OBSTRUCTION, OUT]) and bottom not in [OUT, OBSTRUCTION]) # CORNER INSIDE BECAUSE BLOCK                        
                    ):
                        posibilities.append(F)                    
                    # SEVEN
                    if (
                        # (top == OUT and right == OUT) or # GRID CORNER
                        (left in [HORIZONTAL, L, F] and bottom in [VERTICAL, L, J]) or # OBVIOUS OPTION TO JOIN NEIGHBORS
                        (top in [L, J, HORIZONTAL, OBSTRUCTION, OUT] and right in [L, F, VERTICAL, OBSTRUCTION, OUT] and bottom not in [OUT, OBSTRUCTION]) # CORNER INSIDE BECAUSE BLOCK                        
                    ):
                        posibilities.append(SEVEN)                    
                    # L
                    if (
                        # (left == OUT and bottom == OUT) or # GRID CORNER
                        (top in [VERTICAL, F, SEVEN] and right in [HORIZONTAL, J, SEVEN]) or # OBVIOUS OPTION TO JOIN NEIGHBORS
                        (bottom in [SEVEN, F, HORIZONTAL, OBSTRUCTION, OUT] and left in [J, SEVEN, VERTICAL, OBSTRUCTION, OUT] and top not in [OUT, OBSTRUCTION]) # CORNER INSIDE BECAUSE BLOCK
                    ):
                        posibilities.append(L)
                    # J
                    if (
                        # (right == "" and bottom == "") or # GRID CORNER
                        (top in [VERTICAL, F, SEVEN] and left in [HORIZONTAL, F, L]) or # OVBIOUS OPTION TO JOIN NEGHBORS
                        (bottom in [SEVEN, F, HORIZONTAL, OBSTRUCTION, OUT] and right in [L, F, VERTICAL, OBSTRUCTION, OUT] and top not in [OUT, OBSTRUCTION]) # CORNER INSIDE BECAUSE BLOCK                        
                    ):
                        posibilities.append(J)
                    
                    
                    
                    if len(posibilities) == 1:
                        grid[row][col] = posibilities[0]
                        restored = 1 if restored == -1 else restored + 1
                        
    print("Day 9 part 1, result " + str(timeToPrint(grid)))
    
number9_1()