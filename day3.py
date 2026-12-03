EMPTY = "."
TREE = "#"

def getTreesInRow(grid, row, col):
    aux = grid[row][col + 1:]
    offset = col + 1
    
    res = []
    while TREE in aux:
        pos = aux.index(TREE)
        res.append(pos + offset)
        offset += pos + 1
        aux = aux[pos + 1:]
        
    return res

def getTreesInColumn(grid, row, col):
    aux = []
    for i in range(row + 1, len(grid)):
        aux.append(grid[i][col])
    
    res = []
    offset = row + 1
    while TREE in aux:
        pos = aux.index(TREE)
        res.append(pos + offset)
        offset += pos + 1
        aux = aux[pos + 1:]
        
    return res

def isSquare(grid, point_1, point_2):
    row_1, col_1 = point_1
    row_2, col_2 = point_2
    
    square_side = col_2 - col_1
    row_3, col_3 = row_1 + square_side, col_1
    row_4, col_4 = row_1 + square_side, col_2
    
    if row_3 < len(grid) and row_4 < len(grid) and col_3 < len(grid[row_3]) and col_4 < len(grid[row_4]):
        if (
            grid[row_3][col_3] == TREE and 
            grid[row_4][col_4] == TREE
        ): 
            return [row_1, col_1, row_2, col_2, row_3,  col_3, row_4, col_4]
    
    return None
    
def number3_1():
    grid = []
    squares = set()
    
    dataFile = open("data/day3.txt", "r")
    for s_line in dataFile:
        s_line = s_line.replace("\n", "")
        grid.append(list(s_line))
        
    for row in range(0, len(grid)):
        for col in range(0, len(grid[row])):
            if grid[row][col] == EMPTY:
                continue
            
            trees_in_row = getTreesInRow(grid, row, col)
            for tree in trees_in_row:
                aux = isSquare(grid, (row, col), (row, tree))
                if aux != None:
                    square = ((aux[0], aux[1]),(aux[2], aux[3]),(aux[4], aux[5]),(aux[6], aux[7]))
                    squares.add(square)
    
    print("Day 3, part 1 result: Number of squares is " + str(len(squares)))
    
def isSquareRotated(grid, point_1,  point_2):
    row_1, col_1 = point_1
    row_2, col_2 = point_2
        
    offset_row = row_2 - row_1
    offset_col = col_2 - col_1
    
    row_3 = row_2 + offset_col
    col_3 = col_2 - offset_row
    row_4 = row_3 - offset_row
    col_4 = col_3 - offset_col
    
    if 0 <= row_3 < len(grid) and 0 <= row_4 < len(grid) and 0 <= col_3 < len(grid[row_3]) and 0 <= col_4 < len(grid[row_4]):
        if (
            grid[row_3][col_3] == TREE and 
            grid[row_4][col_4] == TREE
        ): 
            return [row_1, col_1, row_2, col_2, row_3,  col_3, row_4, col_4]
        
    return None
       
def getTreesInRowRotated(grid, row, col, endrow):
    aux = grid[endrow][col + 1:]
    offset = col + 1
    
    res = []
    while TREE in aux:
        pos = aux.index(TREE)
        res.append(pos + offset)
        offset += pos + 1
        aux = aux[pos + 1:]   
        
    return res

def number3_2():
    grid = []
    squares = set()
    
    dataFile = open("data/day3.txt", "r")
    for s_line in dataFile:
        s_line = s_line.replace("\n", "")
        grid.append(list(s_line))
        
    for row in range(0, len(grid)):
        for col in range(0, len(grid[row])):
            if grid[row][col] == EMPTY:
                continue
            
            for r in range(row, len(grid)):
                trees_in_row = getTreesInRowRotated(grid, row, col, r) 
                for tree in trees_in_row:
                    aux = isSquareRotated(grid, (row, col), (r, tree))
                    if aux != None:
                        square = ((aux[0], aux[1]),(aux[2], aux[3]),(aux[4], aux[5]),(aux[6], aux[7]))
                        squares.add(square)
    
    print("Day 3, part 2 result: Number of squares is " + str(len(squares)))
            
number3_1()
number3_2()