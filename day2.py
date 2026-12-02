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
    
number2_1()