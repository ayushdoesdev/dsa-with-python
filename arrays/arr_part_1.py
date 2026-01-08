"""
An array is a collection of items of the same variable type that are stored at contiguous memory locations.

n Python, a list doesn't store actual values directly. Instead, it stores references (pointers) to objects in memory. This means numbers, strings and booleans are separate objects in memory and the list just keeps their addresses.
"""


def intro():
    # arrays in python are
    arr = [] # list they are

    arr = [1, 2, 3, 4, 5]


    arr = [
        [1, 3],
        4,
        "Ayush"
    ]
    print(arr)


"""
Input: arr[] = [10, 20, 30, 40, 50]
Output: 10 30 50
Explanation: Print the first element (10), skip the second element (20), print the third element (30), skip the fourth element(40) and print the fifth element(50).
"""
def alternate_elements_of_arr():
    arr = [10, 20, 30, 40, 50]
    
    for i in range(0, len(arr), 2):
        print(arr[i], end=" ")


"""
during recursion
we will pass the original array
then increment index 
and then append in result
the index should be less than len(arr)

"""
def alternate_elements_of_arr_recursion():
    def alternate_elem(arr: list, index: int = 0, res: list = []):
        if index < len(arr):
            res.append(arr[index])
            index += 2
            alternate_elem(arr, index, res)
        return res
    arr = [10, 20, 30, 40, 50, 99, 122]
    print(alternate_elem(arr))



"""
Leaders in an array

An element is a Leader if it is greater than or equal to all the elements to its right side.

Input: arr[] = [16, 17, 4, 3, 5, 2]
Output: [17 5 2]
Explanation: 17 is greater than all the elements to its right i.e., [4, 3, 5, 2], therefore 17 is a leader. 5 is greater than all the elements to its right i.e., [2], therefore 5 is a leader. 2 has no element to its right, therefore 2 is a leader.

shows that the rightmost is always a leader
then reverse back 
check if it greater than the rightmost
if yes then save it as a leader and use it to match further
then repeat the process
"""
def leaders_in_arr():
    arr = [16, 17, 4, 3, 5, 2]
    leader = arr[-1]
    leader_arr = [leader]
    for i in range(len(arr) - 2, -1, -1):
        print(arr[i])
        if arr[i] > leader:
            leader = arr[i]
            leader_arr.append(leader)
    print(leader_arr[::-1])


"""Check if an Array is Sorted"""
def is_sorted():
    arr = [10, 200, 30, 40, 50]
    sorted_arr = sorted(arr)

    print(
        "Sorted" if arr == sorted_arr else "Not sorted"
    )

"""
This check if previous number is greater than the next number or not
if it greater then it is not sorted
"""
def is_sorted_iterative():
    arr = [10, 20, 300, 40, 50]

    n = len(arr)

    for i in range(1, n):
        if arr[i - 1] > arr[i]:
            print("Not Sorted")
            break
    else:
        print("Sorted")


def is_sorted_recursive():
    def is_sorted(arr, n):
        if n == 0 or n == 1:
            return True
        
        return (arr[n - 1] >= arr[n - 2] and is_sorted(arr, n - 1))
    arr = [10, 20, 30, 40, 50]
    n = len(arr)

    print("Sorted" if is_sorted(arr, n) else "Not sorted")


"""Remove duplicates from Sorted Array"""
def remove_duplicates_from_sorted():
    arr = [1, 2, 2, 2, 2, 2, 3, 3, 4, 5, 5]

    return_1 = list(set(arr))

    print(return_1)

    print("1------------------")

    """Another way is that we can create a new array
    and check if that number is not in the new array"""
    unique_array = []
    for elem in arr:
        if elem not in unique_array:
            unique_array.append(elem)
    print(return_1)


    print("2------------------")
    """but above the issue is if elem not in unique_array
    means it also perform linear search
    so loop + in -> O(n2)
    replace the index by the unique array and then 
    print till the got index"""
    # Using Hash Set - Works for Unsorted Also - O(n) Time and O(n) Space
    seen = set()
    arr_1 = [1, 2, 2, 2, 2, 2, 3, 3, 4, 5, 5]
    idx = 0     # to start from 0 index from
    for i in range(len(arr_1)):
        if arr_1[i] not in seen:
            seen.add(arr_1[i])
            arr_1[idx] = arr_1[i]
            idx += 1
    print(arr_1[:idx])

    print("3------------------")
    """
    Doing it without hashset
    see all the elements are sorted so what will happen that
    [1, 2, 2, 2, 2, 2, 3, 3, 4, 5, 5]
    loop and check
    arr[1] != arr[0] => 1, 2 [store arr[1]]
    arr[2] != arr[1] => 2, 2 [avoid]
    ...
    arr[5] != arr[6] => 2, 3 [store arr[5]]

    using idx bcoz idx increases only if condition is met but i increases regads of each element
    """
    arr_2 = [1, 2, 2, 2, 2, 2, 3, 3, 4, 5, 5]
    idx = 1
    for i in range(1, len(arr_2)):
        if arr_2[i - 1] != arr_2[i]:
            arr_2[idx] = arr_2[i]
            idx += 1
    print(arr_2[:idx])





