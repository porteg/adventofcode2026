OBSTRUCTION = "#"
DAMAGED = "."
VERTICAL = "|"
HORIZONTAL = "-"
F = "F"
SEVEN = "7"
L = "L"
J = "J"

def getValue(grid, row, col):
    res = ""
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
                    
                    if top == "":
                        
                    elif top == OBSTRUCTION:
                        
                    elif top == DAMAGED:
                        
                    elif top == HORIZONTAL:
                        
                    elif top == VERTICAL:
                        
                    elif top == F:
                        
                    elif top == SEVEN:
                        
                    elif top == J:
                    
                    elif top == L:
                        
                        
                        
                    
                    
                    
                    
                    
                    
                    
                              
                    posibilities = []          
                    # VERTICAL
                    if top in [VERTICAL, F, SEVEN] and bottom in [VERTICAL, L, J]:
                        posibilities.append(VERTICAL)
                    # HORIZONTAL
                    if left in [HORIZONTAL, L, F] and right in [HORIZONTAL, SEVEN, J]: 
                        posibilities.append(HORIZONTAL)
                    # L
                    if (
                        (left == "" and bottom == "") or 
                        (
                            # CONDICIONES TOP
                            (top in [VERTICAL, SEVEN, F, DAMAGED]) and
                            # CONDICIONES BOTTOM
                            (bottom in ["", OBSTRUCTION, HORIZONTAL, SEVEN, F]) and
                            # CONDICIONES LEFT
                            (left in ["", OBSTRUCTION, VERTICAL, J, SEVEN, DAMAGED]) and
                            # CONDICIONES RIGHT
                            (right in [HORIZONTAL, J, SEVEN, DAMAGED])
                        )
                    ):
                        posibilities.append(L)
                    # J
                    if (
                        (right == "" and bottom == "") or 
                        (                        
                            # CONDICIONES TOP
                            (top in [VERTICAL, SEVEN, F, DAMAGED]) and
                            # CONDICIONES BOTTOM
                            (bottom in ["", OBSTRUCTION, HORIZONTAL, SEVEN, F]) and
                            # CONDICIONES LEFT
                            (left in [HORIZONTAL, L, F, DAMAGED]) and
                            # CONDICIONES RIGHT
                            (right in ["", OBSTRUCTION, VERTICAL, L, F, DAMAGED])
                        )
                    ):
                        posibilities.append(J)
                    # SEVEN
                    if (
                        (top == "" and right == "") or 
                        (
                            # CONDICIONES TOP
                            (top in ["", HORIZONTAL, J, L]) and
                            # CONDICIONES BOTTOM
                            (bottom in [VERTICAL, L, J, DAMAGED]) and
                            # CONDICIONES LEFT
                            (left in [HORIZONTAL, L, F, DAMAGED]) and 
                            # CONDICIONES RIGHT                        
                            (right in ["", OBSTRUCTION, VERTICAL, F, L, DAMAGED])
                        )
                    ):
                        posibilities.append(SEVEN)
                    # F
                    if(
                        (top == "" and left == "") or 
                        (
                            # CONDICIONES TOP
                            (top in ["", HORIZONTAL, L, J]) and
                            # CONDICIONES BOTTOM
                            (bottom in [VERTICAL, L, J, DAMAGED]) and
                            # CONDICIONES LEFT
                            (left in ["", OBSTRUCTION, VERTICAL, J, SEVEN, DAMAGED]) and
                            # CONDICIONES RIGHT                        
                            (right in [HORIZONTAL, SEVEN, J, DAMAGED])
                        )
                    ):
                        posibilities.append(F)
                    
                    if len(posibilities) == 1:
                        grid[row][col] = posibilities[0]
                        restored = 1 if restored == -1 else restored + 1
                        
    print("Day 9 part 1, result " + str(timeToPrint(grid)))
    
number9_1()