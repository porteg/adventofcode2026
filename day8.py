# step starts in 1
def getChars(seed, step):
    l = len(seed)
    index = step - 1
    if index >= l:
        index = index % l
    
    res = ""
    for i in range(0, step):
        pos = index + i
        pos = pos % l
        res = res + seed[pos]

    return res[::-1]

def number8_1():
    seed = "wjckrnfd"
    p_start = 1676
    p_length = 16
    
    chain = seed
    step = 1
    while len(chain) < p_start + p_length:
        aux = getChars(chain, step)
        chain = chain + aux
        step += 1
    
    print("Day 8 part 1, result " + chain[p_start - 1:p_start + p_length - 1])
    
def number8_2():
    seed = "wjckrnfd"
    p_start = 1000000000000001676
    p_length = 16
    
    chain = seed
    step = 1
    while len(chain) < p_start + p_length:
        aux = getChars(chain, step)
        chain = chain + aux
        step += 1
    
    print("Day 8 part 2, result " + chain[p_start - 1:p_start + p_length - 1])
    
number8_1()
number8_2()