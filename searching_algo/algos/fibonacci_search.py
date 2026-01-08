"""
Fibonacci Search is a comparison-based technique that uses Fibonacci numbers to search an element in a sorted array.

Similarities of Fibonacci Search with Binary Search 
 - Works for sorted arrays
 - A Divide and Conquer Algorithm.
 - Has Log n time complexity.
"""


def fib_search():
    arr = [2, 3, 4, 10, 40, 70, 80, 81, 82, 90]
    target = 10


    n = len(arr)

    # define the first three fib numbers
    a, b, c = 0, 1, 1

    # iterate till c is smaller to n
    while c < n:
        a, b = b, c
        c = a + b
    
    # marks the eliminated range from front
    offset = -1

    while c > 1:

        # check if a is valid location
        i = min(offset + a, n - 1)
        
        # if target is greater than the value at index a,
        # cut the subarray array from offset to i  
        if arr[i] < target:
            c, b = b, a
            a = c - b
            offset = i

        # else if x is greater than the value at 
        # index a,cut the subarray after i+1
        elif arr[i] > target:
            c = a
            b = b - a
            a = c - b

        # else if element found, return index
        else:
            return i
    
    # comparing the last element with x
    if b and arr[offset + 1] == target:
        return offset + 1
    
    # element not found, return -1
    return -1
        
# print(fib_search())
