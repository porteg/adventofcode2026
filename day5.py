import itertools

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

    numbers = set()
    for i in range(1, 4):
        combs = itertools.product(buttons, repeat=i)
        for combination in combs:
            value = "0"
            for button in combination:
                value = buttonPress(value, button)
            numbers.add(value)

    total = 0
    for value in numbers:
        total += int(value)

    print("Day 5 part 1, the result is " + str(total))


    

number5_1()


