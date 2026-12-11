import itertools

UNKNOWN = "?"

def getCombinations(letters, number):
    res = []
    if len(letters) == 1:
        return [(letters[0])]
    if len(letters) == number:
        res = list(itertools.permutations(letters))
    else:
        for product in itertools.product(letters, repeat=number):
            if set(product) == set(letters):
                res.append(product)
    return res

def isRightCombination(combination, pattern):
    index = 0
    for pos in range(0, len(pattern)):
        x = pattern[pos]
        if x == UNKNOWN or x == combination[index]:
            if pos == len(pattern) - 1:
                return True
            else:
                index = (index + 1) % len(combination)
        else: 
            return False

def number4_1():
    dataFile = open("data/day4.txt", "r")

    instructions = 0    
    for s_line in dataFile:
        s_line = s_line.replace("\n", "")
        
        letters = []
        pattern = list(s_line)
        for letter in pattern:
            if letter != UNKNOWN:
                letters.append(letter)

        if len(letters) == 0:
            letters.append("r")

        letters = list(set(letters))

        for i in range(len(letters), len(pattern) + 1):
            combinations = getCombinations(letters, i)
            found = False
            for combination in combinations:
                if isRightCombination(combination, pattern):
                    instructions += i
                    found = True
                    break
            if found:
                break

    print("Day 4 part 1, result is " + str(instructions))           

def number4_2():
    dataFile = open("data/day4.txt", "r")

    instructions = 0    

    s_line = ""
    for line in dataFile:
        s_line = s_line + line.replace("\n", "")

    letters = []
    pattern = list(s_line)
    letters = list(set(pattern))
    letters.remove(UNKNOWN)

    positions = dict()
    i = 0
    for i in range(0, len(pattern)):
        letter = pattern[i]
        if letter != UNKNOWN:
            if letter in positions.keys():
                positions[letter].append(i)
            else:
                positions[letter] = [i]

    found = False
    solution = ""
    for m in range(1, len(pattern)):
        aux = ""
        posibilities = [aux]
        for i in range(0, m):
            if pattern[i] in letters:
                posibilities = [x + pattern[i] for x in posibilities]
            else:
                aux_posibilities = posibilities.copy()
                posibilities = []
                for letter in letters:
                    if notConflict(letter, positions, m, i, len(pattern)):
                        new_options = [x + letter for x in aux_posibilities]
                        posibilities.extend(new_options)
                if len(posibilities) == 0:
                    break

        for posibility in posibilities:
            if isRightCombination(posibility, pattern):
                found = True
                solution = posibility
                break

        if found:
            break

    print("Day 4 part 2, result is " + str(len(solution)))
                        
def notConflict(letter, positions, comb_length, letter_pos, limit):
    index = 1
    current = (index * comb_length) + letter_pos    
    while current < limit:        
        for key in positions.keys():
            if letter == key:
                continue
            else:
                if current in positions[key]: # is a conflict
                    return False

        index += 1
        current = (index * comb_length) + letter_pos    

    return True

number4_1()
number4_2()        