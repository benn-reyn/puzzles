
def multiples_of_3_or_5(max):
    total = 0
    for i in range(max):
        if ((i % 3 == 0) or (i % 5 == 0)):
            total += i
    return total
    
print(multiples_of_3_or_5(1000))