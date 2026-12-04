UNKNOWN = "?"

def number4_1():
    dataFile = open("data/day4.txt", "r")
    
    for s_line in dataFile:
        s_line = s_line.replace("\n", "")
        
        letters = []
        pattern = list(s_line)
        for letter in pattern:
            if letter != UNKNOWN:
                letters.append(letter)
                
        