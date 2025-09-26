#prime factors of 13195 are 5,7,13,29
#what is the largest prime factor of the number 600851475143

import numpy as np
n=600851475143

def primeFactorization(n):
    primeFactors = []
    div = 2
    while (n != 1):
        if (n % div == 0):
            n //= div #floor division for integer precision
            primeFactors.append(div)
        div += 1
    return primeFactors

print("The prime factors of {} are: {}".format(n, primeFactorization(n)))
print(len(primeFactorization(n)))