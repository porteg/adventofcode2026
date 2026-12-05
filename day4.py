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

number4_1()
        