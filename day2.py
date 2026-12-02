def number2_1():
    dataFile = open("data/day2.txt", "r")
    
    s_line = dataFile.readline()
    s_line = s_line.replace("\n", "")
    
    waypoints = list("roygbv")
    currentwp = waypoints[0]
    steps = 0
    for nextwp in list(s_line):
        current_pos = waypoints.index(currentwp)
        new_pos = waypoints.index(nextwp)
        
        if new_pos > current_pos:
            steps += new_pos - current_pos
        elif new_pos < current_pos:
            steps += new_pos + 1 + (len(waypoints) - 1 - current_pos)
        else:
            steps += len(waypoints)
        
        currentwp = waypoints[new_pos]
    
    print("Day 2 part 1 result is " + str(steps))
    
def number2_2():
    dataFile = open("data/day2.txt", "r")
    
    s_line = dataFile.readline()
    s_line = s_line.replace("\n", "")
    
    waypoints = list("roygbv")
    currentwp = waypoints[0]
    steps = 0
    program = list(s_line)
    
    while len(program) > 0:
        if steps == 0 and program.count(currentwp) > 0:
            steps += len(waypoints) * program.count(currentwp)
        elif steps != 0 and program.count(currentwp) > 0:
            steps += len(waypoints) * (program.count(currentwp) - 1)
            
        if program.count(currentwp) > 0:
            s_program = "".join(program)
            s_program = s_program.replace(currentwp, "")
            program = list(s_program)
            
        if len(program) == 0:
            break
        
        current_pos = waypoints.index(currentwp)
        aux_pointer = current_pos
        
        found = False
        while not found:
            if aux_pointer > 0:
                aux_pointer = aux_pointer - 1         
            else:
                aux_pointer = len(waypoints) - 1
                
            nextwp = waypoints[aux_pointer]
            if program.count(nextwp) > 0:                
                found = True
                if aux_pointer > current_pos:
                    steps += aux_pointer - current_pos
                elif aux_pointer < current_pos:
                    steps += aux_pointer + 1 + (len(waypoints) - 1 - current_pos)
                else:
                    steps += len(waypoints)
                        
                currentwp = waypoints[aux_pointer]
                current_pos = aux_pointer
    
    print("Day 2 part 2 result is " + str(steps))
        
number2_1()
number2_2()