import math

# step starts in 1
def getChars(seed, step):
    l = len(seed)
    index = step - 1
    if index >= l:
        index = index % l
    
    # res = ""
    # for i in range(0, step):
    #     pos = index + i
    #     pos = pos % l
    #     res = res + seed[pos]
    res = seed[index:index + step]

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
    p_start_orig = 1676 
    offset = 100000000000000
    p_length = 16
    L = len(seed)
    
    chain = ""
    for i in range(0, p_length):
        p_start = p_start_orig + offset +  + i
        while p_start > L:
            
            x = p_start - L
            sqrt_res = math.isqrt(1 + 8 * x)
            result = (-1 + sqrt_res) // 2
            while (result * (result + 1)) // 2 < x:
                result += 1
            
            seed_prev_length = L + ((result - 1) * result) // 2 
            d = p_start - seed_prev_length
            p_start = int(2 * result - d)
        
        chain = chain + seed[p_start - 1]
    
    print("Day 8 part 2, result " + chain)
    
number8_1()
number8_2()