"""
1. Alternate elements of an array

Given an array arr[], the task is to print every alternate element of the array starting from the first element.

Input: arr[] = [10, 20, 30, 40, 50]
Output: 10 30 50
Explanation: Print the first element (10), skip the second element (20), print the third element (30), skip the fourth element(40) and print the fifth element(50).

Input: arr[] = [-5, 1, 4, 2, 12]
Output: -5 4 12

"""

def alternate_arr_elements(arr):
    # take 1st element, skip next and take third
    alternate_arr = []
    for index, elem in enumerate(arr):
        if index % 2 == 0:
            alternate_arr.append(elem)
    return alternate_arr

# print(alternate_arr_elements([10, 20, 30, 40, 50]))
# print(alternate_arr_elements([-5, 1, 4, 2, 12]))


# here I am doing optimized version of alternate_arr_elements trying to use list comprehension
def alternate_arr_elements_2(arr: list):
    return [
        elem for index, elem in enumerate(arr) if index % 2 == 0 
    ]

# print(alternate_arr_elements_2([10, 20, 30, 40, 50]))
# print(alternate_arr_elements_2([-5, 1, 4, 2, 12]))


# another can we use is loop by length and skip by 2
def alternate_arr_elements_3(arr: list):
    return [
        arr[i] for i in range(0, len(arr), 2)
    ]

# print("alternate_arr_elements_3-----------")
# print(alternate_arr_elements_3([10, 20, 30, 40, 50]))
# print(alternate_arr_elements_3([-5, 1, 4, 2, 12]))


# another ways we can do
def alternate_arr_elements_4(arr: list):
    # 1. Using Python slicing (most concise)
    alternate_arr_1 = arr[::2]

    # 2. Using itertools.islice (functional style)
    from itertools import islice
    alternate_arr_2 = list(islice(arr, 0, None, 2))

    # Using numpy (if dealing with large numeric arrays)
    # import numpy as np # type: ignore
    # alternate_arr_3 = np.array(arr)[::2].tolist()

    return {
        "alternate_arr_1": alternate_arr_1,
        "alternate_arr_2": alternate_arr_2
    }


# print("alternate_arr_elements_4-----------")
# print(alternate_arr_elements_4([10, 20, 30, 40, 50]))
# print(alternate_arr_elements_4([-5, 1, 4, 2, 12]))


"""------------------------------------------------"""

"""
Leaders in an array

Given an array arr[] of size n, the task is to find all the Leaders in the array. An element is a Leader if it is greater than or equal to all the elements to its right side.

Note: The rightmost element is always a leader.


Input: arr[] = [16, 17, 4, 3, 5, 2]
Output: [17 5 2]
Explanation: 17 is greater than all the elements to its right i.e., [4, 3, 5, 2], therefore 17 is a leader. 5 is greater than all the elements to its right i.e., [2], therefore 5 is a leader. 2 has no element to its right, therefore 2 is a leader.

Input: arr[] = [1, 2, 3, 4, 5, 2]
Output: [5 2]
Explanation: 5 is greater than all the elements to its right i.e., [2], therefore 5 is a leader. 2 has no element to its right, therefore 2 is a leader.

"""

def leaders_in_arr(arr: list):
    leader_arr = []
    for i in range(len(arr)):
        is_leader = True
        for j in range(i + 1, len(arr)):
            if arr[j] > arr[i]:
                is_leader = False
                break
        if is_leader:
            leader_arr.append(arr[i])

    return leader_arr


def leaders_in_array_with_for_else(arr: list):
    leader_arr = []
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[j] > arr[i]:
                break
        else:
            leader_arr.append(arr[i])
    return leader_arr


print(leaders_in_array_with_for_else([16, 17, 4, 3, 5, 2]))
print(leaders_in_array_with_for_else([1, 2, 3, 4, 5, 2]))

"""
Using Suffix Maximum - O(n) Time and O(1) Space:
The idea is to scan all the elements from right to left in an array and keep track of the maximum till now. When the maximum changes its value, add it to the result. Finally reverse the result 

Loop from right to left
[16, 17, 4, 3, 5, 2]

max = 2

elem = 5, max = 2
max = 5, append it

3 < 5 x
4 < 5 x
17 > 5 so max = 17 append
"""

def leaders_in_arr_2(arr: list):
    max_right = arr[-1]    # last elem
    leader_arr = [max_right]

    # loop from right to left
    # we don't need to loop from last step as it is already leader so we already capured in the variable
    for i in range(len(arr) - 2, -1, -1):
        if arr[i] > max_right:
            max_right = arr[i]
            leader_arr.append(max_right)
    leader_arr.reverse()
    return leader_arr


# print(leaders_in_arr_2([16, 17, 4, 3, 5, 2]))
# print(leaders_in_arr_2([1, 2, 3, 4, 5, 2]))








