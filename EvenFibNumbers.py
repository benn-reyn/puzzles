#find sum of of even valued fibonacci terms that do not exceed 4 million

import numpy as np
cumSumEven = 0
def fib(n):
    fibs = np.array([0,1])

    while True: 
        next = fibs[-1] + fibs[-2]
        if next > n:
            break
        fibs = np.append(fibs, next)
    cumSumEven = fibs[fibs % 2 == 0].sum()
    return cumSumEven
    
print(fib(4000000))

    
