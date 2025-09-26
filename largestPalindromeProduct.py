#A palindromic number reads the same both ways. The largest palindrome made from
#the product of two 2 digit numbers is 9009=91*99
#Find the largest palindorm made from the product of two 3-digit numbers

import numpy as np 

def largestPalindrome():
    digitNum = 3
    n1 = find_max(digitNum)
    start = n1**2
    largestFactors = recursiveSearch(start, digitNum)
    print(largestFactors)
    
def recursiveSearch(start, digitNum):
        start = find_palindrome(start)
        temp = factorSearch(start, digitNum)
        if (temp != 0):
            factor1 = temp
            factor2 = start // factor1
            return (factor1, factor2, start)
        else:
            return recursiveSearch(start-1, digitNum)



def find_max(digitNum):
    return (10**digitNum)-1

def find_palindrome(start):
    while (start != int(str(start)[::-1])):
        start -= 1
    return start

def factorSearch(n, digitNum):
    factor1 = int(np.sqrt(n))
    while (factor1 >= 100):
        if (n % factor1 == 0) and (len(str(factor1)) == digitNum) and (len(str(n // factor1)) == digitNum):
            return factor1
        else: factor1 -= 1

    return 0

largestPalindrome()