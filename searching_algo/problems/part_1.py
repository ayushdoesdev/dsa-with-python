"""
Largest element in an Array
"""

def largest_elem():
    arr = [10, 20, 11, 9, 15, 99, 7, 8]

    # Iterative Approach - O(n) Time and O(1) Space
    max_elem = arr[0]
    max_idx = 0

    for idx, val in enumerate(arr):
        if val > max_elem:
            max_elem = val
            max_idx = idx

    print(f"The max value is {max_elem} present at {max_idx} index")

    print("-----------")

    # Using Library Methods - O(n) Time and O(1) Space
    print(f"Max value is {max(arr)}")


# ---------------------------------------


"""Second Largest Element in an Array"""

# ** Naive approach **
def second_largest():
    arr = [10, 20, 11, 9, 15, 99, 7, 8, 99]

    """
    Naive approach

    is to sort [1, 2, 3, 4, 5]
    then check start from second last index and see if it is not equal 
    to last largest element
    if yes move forward

    for example after sort [1, 2, 3, 4, 5, 5] - see that 5 also appears 
    on second last but it is largest so
    """

    arr.sort()
    # print(arr)

    for i in range(len(arr) - 2, -1, -1):
        if arr[i] != arr[-1]:
            return arr[i]
        
    
# print(f"second largest is {second_largest()}")

# ** EXPECTED APPROACH **  
def second_largest_2():
    arr = [10, 20, 11, 9, 15, 87, 99, 7, 8, 99]

    first, second = float('-inf'), float('-inf')

    for val in arr:
        if val > first:
            first, second = val, first
        elif val > second and val < first:
            second = val
    
    print(f"second largest is {second}")

# second_largest_2()


"""
Largest three distinct elements in an array
    Input: arr[] = [10, 4, 3, 50, 23, 90]
    Output: [90, 50, 23]

    Input: arr[] = [10, 9, 9]
    Output: [10, 9]
    There are only two distinct elements

    Input: arr[] = [10, 10, 10]
    Output: [10]
    There is only one distinct element

    Input: arr[] = []
    Output: []
"""

def three_largest():
    arr = [10, 4, 3, 50, 23, 90]

    first, second, third = float('-inf'), float('-inf'), float('-inf')
    
    for val in arr:
        if val > first:
            first, second, third = val, first, second
        elif second < val < first:
            second, third = val, second
        elif third < val < second:
            third = val
    
    print("The three largest nums are:", first, second, third, sep="\n")

# three_largest()

"""
Find the Missing Number

Input: arr[] = [8, 2, 4, 5, 3, 7, 1]
Output: 6
Explanation: All the numbers from 1 to 8 are present except 6.

Input: arr[] = [1, 2, 3, 5]
Output: 4
Explanation: Here the size of the array is 4, so the range will be [1, 5]. The missing number between 1 to 5 is 4
"""

def missing_num():
    arr = [1, 2, 3, 5]

    n = len(arr)

    for i in range(1, n + 1):
        if i not in arr:
            missing = i
            break

    print("Missing num is:", missing)

    print("--------------")

    """
    Find the sum of array
    then sum of len(arr) + 1
    """
    arr = [8, 2, 4, 5, 3, 7, 1]
    n = len(arr) + 1        # bcoz 1 num is missing and 1, 2, 3, 4, ...

    sum_arr = sum(arr)
    total_sum = n * (n + 1) // 2

    print(
        f"The missing value is {total_sum - sum_arr}"
    )




# missing_num()


"""Find the first repeating element in an array of integers

Input: arr[] = {10, 5, 3, 4, 3, 5, 6}
Output: 5 
Explanation: 5 is the first element that repeats

Input: arr[] = {6, 10, 5, 4, 9, 120, 4, 6, 10}
Output: 6 
Explanation: 6 is the first element that repeats"""

def repeating_elements():
    arr = [10, 5, 3, 4, 3, 5, 3, 6]
    seen = set()
    min_index = float('inf')

    for i in range(len(arr) - 1, -1, -1):
        if arr[i] in seen:
            # we could have also used min_index = min(min_index, i)
            # but when scanning right → left, i will always be smaller 
            # than the previous stored index.
            min_index = i
        else:
            seen.add(arr[i])
    

    print("First repeating element is:", arr[min_index], ", and the index is", min_index)

repeating_elements()

    




    