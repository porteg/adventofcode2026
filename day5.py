import functools

functools.cache
def getValue(value, combination):
    aux = value
    for button in combination:
        aux = buttonPress(aux, button)
        if len(aux) > 4:
            return None
        
    return aux


@functools.cache
def buttonPress(value, button):
    aux = value
    if "*" in button:
        number = int(button[-2])
        aux = str(int(aux) * number)
    elif "/" in button:
        number = int(button[-2])
        aux = str(int(aux) // number)
    elif "->" in button:
        orig = button[1]
        new = button[-2]
        aux = aux.replace(orig, new)
    elif "oct" in button:
        aux = oct(int(aux))
        aux = aux[2:]        
    elif "bksp" in button:
        if len(aux) == 1:
            aux = "0"
        else:
            aux = aux[:-1]
    else:
        if aux == "0":
            aux = str(button[1])
        else: 
            aux = aux + str(button[1])

    return aux

def number5_1():
    dataFile = open("data/day5.txt")

    s_line = dataFile.readline()
    s_line = s_line.replace("\n", "")

    buttons = s_line.split(" ")    

    numbers = set("0")
    for i in range(1, 4):
        aux = set()
        for button in buttons:
            for number in numbers:
                value = buttonPress(number, button)
                aux.add(value)
        numbers = numbers.union(aux)
        
    total = sum(list(map(int, list(numbers))))
    
    print("Day 5 part 1, the result is " + str(total))

def number5_2():
    dataFile = open("data/day5.txt")

    s_line = dataFile.readline()
    s_line = s_line.replace("\n", "")

    buttons = s_line.split(" ")    

    numbers = set("0")
    added = True
    while added:     
        aux = set()
        l_aux = len(numbers)
        for button in buttons:
            for number in numbers:
                value = buttonPress(number, button)
                if len(value) <= 4:
                    aux.add(value)
        numbers = numbers.union(aux)
        if l_aux == len(numbers):
            added = False

    total = sum(list(map(int, list(numbers))))
    
    print("Day 5 part 2, the result is " + str(total))
    
number5_1()
number5_2()


