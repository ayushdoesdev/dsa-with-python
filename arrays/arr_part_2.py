def reverse_array():
    arr = [1, 4, 3, 2, 6, 5]  

    arr.reverse()

    print(arr)

    print("-------------------")

    print(arr[::-1])

    print("-------------------")
    """
    replace first with last and last with 1st 
    while keep the middle as same

    get the middle index by len // 2
    """
    arr = [1, 2, 3, 4, 5, 6, 7]
    arr_len = len(arr)
    middle = arr_len // 2
    idx = 0
    # this is also known as two pointer
    while idx < middle:
        arr[idx], arr[arr_len - 1 - idx] = arr[arr_len - 1 - idx], arr[idx]
        idx += 1
    print(arr)


"""Rotate array by K times

Input: arr[] = {1, 2, 3, 4, 5, 6}, d = 2
Output: {5, 6, 1, 2, 3, 4}
Explanation: After first right rotation, arr[] becomes {6, 1, 2, 3, 4, 5} and after the second rotation, arr[] becomes {5, 6, 1, 2, 3, 4}


what here we are doing is shifting 
"""

def rotate_arr():
    arr = [1, 2, 3, 4, 5, 6]
    k = 2

    arr = [1, 2, 3]
    k = 4

    for _ in range(k):
        arr = [arr[-1]] + arr[:len(arr)-1]
    print(arr)

    print("-------------------")

    """
    using maths
    what we will do is use formula
    => (i + k) % len(arr)
    """
    arr = [1, 2, 3, 4, 5, 6]
    k = 2

    # arr = [1, 2, 3]
    # k = 4

    len_arr = len(arr)
    temp_arr = arr.copy()
    for i in range(len_arr):
        arr[(i + k) % len_arr] = temp_arr[i]
    del temp_arr
    print(arr) 

    print("-------------------")
    """
    Preferred logic
    reverse the entire array
    then reverse the first k
    reverse the remaining k

    arr[0], arr[-1] = arr[-1], arr[0] and so on => reverses
    """
    def reverse_array_preferred(arr: list, k: int):
        k = k % len(arr)
        left, right = 0, len(arr) - 1

        # first rotate all elemets
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            # then move the cursor
            left, right = left + 1, right - 1
        
        # now reverse first two -> means till k - 1, 
        # since k is 2 so -1 it
        left, right = 0, k - 1
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left, right = left + 1, right - 1
        
        # then rotate remaining
        # means from k to last
        left, right = k, len(arr) - 1
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left, right = left + 1, right - 1
        
        print(arr)
    # End reverse_array_preferred ----------
    arr = [1, 2, 3, 4, 5, 6]
    k = 2

    arr = [1, 2, 3]
    k = 4
    reverse_array_preferred(arr, k)


"""
Move all Zeros to End of Array

Input: arr[] = [1, 2, 0, 4, 3, 0, 5, 0]
Output: [1, 2, 4, 3, 5, 0, 0, 0]
Explanation: There are three 0s that are moved to the end.


"""

def move_zeroes_to_end():

    """
    first check if 
    arr[i] != 0:
        then do the else condition as it is
    then again a loop and start from the index that we got in else condition till len(arr) and replace it with zero
    """

    arr = [1, 11, 0, 0, 99, 3, 0, 5, 0]
    arr = [0, 0]
    index = 0

    # this will first replace zero with next values
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[index] = arr[i]
            index += 1
    
    # now fill the remaining values with zero
    # alternative to arr[:zero_count+1] + [0] * zero_count
    for i in range(index, len(arr)):
        arr[i] = 0
    
    print(arr)

    print("---------------------")

    """
    here is one more approach by doing swap
    but the only drawback if everytime it swaps even though the nums are non zero

    19:
        arr[0], arr[0] = arr[0], arr[0] => unecessary => index + -> 1
    21:
        arr[1], arr[1] = arr[1], arr[1] => unecessary => index + -> 2
    0:
        skipped - index = 2
    0:
        skipped - index = 2
    69:
        arr[2], arr[4] = arr[4], arr[2]
    and so on
    
    """

    arr = [19, 21, 0, 0, 69, 3, 0, 5, 0]

    index = 0

    for i in range(len(arr)):
        if arr[i] != 0:
            arr[index], arr[i] = arr[i], arr[index]
            index += 1
    print(arr)
    






