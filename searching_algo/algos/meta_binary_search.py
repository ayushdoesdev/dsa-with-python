"""
Meta binary search (also called one-sided binary search by Steven Skiena in The Algorithm Design Manual on page 134) is a modified form of binary search that incrementally constructs the index of the target value in the array. Like normal binary search, meta binary search takes O(log n) time.

Meta Binary Search, also known as One-Sided Binary Search, is a variation of the binary search algorithm that is used to search an ordered list or array of elements. This algorithm is designed to reduce the number of comparisons needed to search the list for a given element.

The advantage of Meta Binary Search over binary search is that it can perform fewer comparisons in some cases, particularly when the target element is close to the beginning of the list. The disadvantage is that the algorithm may perform more comparisons than binary search in other cases, particularly when the target element is close to the end of the list.
"""

"""
Input: [-10, -5, 4, 6, 8, 10, 11], key_to_search = 10
Output: 5

Input: [-2, 10, 100, 250, 32315], key_to_search = -2
Output: 0
"""



def meta_binary_search():

    import math

    arr = [-10, -5, 4, 6, 8, 10, 11]
    target = 4

    n = len(arr)

    # set the number of bits to represent
    # lg = int(math.log2(n - 1)) + 1

    lg = (n - 1).bit_length()

    pos = 0

    for i in range(lg - 1, -1, -1):
        if arr[pos] == target:
            print(pos)
            return pos
        
        # Incrementally construct the
        # index of the target value
        new_pos = pos | (1 << i)    # bitwise OR
        """
        Bitwise OR sets a bit to 1 if either bit is 1.

          0101
        | 0010
        ------
          0111

        What (1 << i) means

            1 << i creates a number with only the i-th bit set.

            i = 0 → 0001  (1)
            i = 1 → 0010  (2)
            i = 2 → 0100  (4)
            i = 3 → 1000  (8)
        """

        # find the element in one
        # direction and update position

        if ((new_pos < n) 
            and
            (arr[new_pos] <= target)
        ):
            pos = new_pos

        # if element found return
        # pos otherwise -1
    res = pos if arr[pos] == target else -1
    print(res)
    return res
            

            


    

    





