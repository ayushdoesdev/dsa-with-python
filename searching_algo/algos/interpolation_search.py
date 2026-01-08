"""
Given a sorted array of n uniformly distributed values arr[], write a function to search for a particular element x in the array. 

The Interpolation Search is an improvement over Binary Search for instances, where the values in a sorted array are uniformly distributed.
(the gaps between consecutive values are roughly the same.) Interpolation constructs new data points within the range of a discrete set of known data points. Binary Search always goes to the middle element to check. On the other hand, interpolation search may go to different locations according to the value of the key being searched. For example, if the value of the key is closer to the last element, interpolation search is likely to start search toward the end side.
"""

def interpolationSearch():
    arr = [10, 12, 13, 16, 18, 19, 20, 21,
           22, 23, 24, 33, 35, 42, 47]
    n = len(arr)

    target = 20

    low = 0
    high = n - 1

    # Since array is sorted, an element present 
    # in array must be in range defined by corner 
    while low <= high and target >= arr[low] and target <= arr[high]:
        if low == high:
            if arr[low] == target:
                return low
            return -1
        
        # Probing the position with keeping 
        # uniform distribution in mind. 
        pos = int(
            low + (((
                float(high - low) / (arr[high] - arr[low])
            )) * (target - arr[low]))
        )

        # if target found
        if arr[pos] == target:
            return pos
        # if target is larger
        elif target > arr[pos]:
            low = pos + 1
        # if target is smaller
        else:
            high = pos - 1

    return -1

def printInterpolationSearch():
    print(interpolationSearch())


def interpolationSearchRecursive():
    arr = [10, 12, 13, 16, 18, 19, 20, 21,
           22, 23, 24, 33, 35, 42, 47]
    n = len(arr)

    target = 21

    low = 0
    high = n - 1

    # func starts
    def interpolationSearchDSA(arr, low, high, target):
        if low <= high and target >= arr[low] and target <= arr[high]:
            pos = int(
                low + (((
                    float(high - low) / (arr[high] - arr[low])
                )) * (target - arr[low]))
            )

            if arr[pos] == target:
                return pos
            elif target > arr[pos]:
                return interpolationSearchDSA(
                    arr,
                    pos + 1,
                    high,
                    target
                )
            else:
                return interpolationSearchDSA(
                    arr,
                    low,
                    pos - 1,
                    target
                )
        
        return -1

    print(interpolationSearchDSA(arr, low, high, target))

        
