import math

def linear_search(unordered_list, target):
    for i, item in enumerate(unordered_list):
        if item == target:
            return i
    return None

def ordered_ls(ordered_list, target):
    for i, item in enumerate(ordered_list):
        if ordered_list[i] > target:
            break
        elif target == item:
            return i
    return None

def binary_search_recursive(ordered_list, start, end, target):
    if start > end:
        return None
    else:
        mid_point = (start + end) // 2
        if ordered_list[mid_point] == target:
            return mid_point
        elif ordered_list[mid_point] > target:
            return binary_search_recursive(ordered_list, start, mid_point - 1, target)
        elif ordered_list[mid_point] < target:
            return binary_search_recursive(ordered_list, mid_point + 1, end, target)

def binary_search_iter(ordered_list, target):
    i = 0
    j = len(ordered_list) - 1
    while i <= j:
        mid_point = (i + j) // 2
        if ordered_list[mid_point] < target:
            i = mid_point + 1
        elif ordered_list[mid_point] > target:
            j = mid_point - 1
        else:
            return mid_point
    return None

def nearest_mid(ordered_list, low_index, high_index, target):
    return math.floor(low_index + ((high_index - low_index) /
                                   (ordered_list[high_index] - ordered_list[low_index]))
                      * (target - ordered_list[low_index]))

def interpolation_search(ordered_list, target):
    high_index = len(ordered_list) - 1
    low_index = 0
    while low_index <= high_index:
        mid = nearest_mid(ordered_list, low_index, high_index, target)
        if ordered_list[mid] < target:
            low_index = mid + 1
        elif ordered_list[mid] > target:
            high_index = mid - 1
        else:
            return mid
    return None

def binary_search(ordered_list, target):
    low_index = 0
    high_index = len(ordered_list) - 1
    while low_index <= high_index:
        mid_point = (low_index + high_index) // 2
        if ordered_list[mid_point] < target:
            low_index = mid_point + 1
        elif ordered_list[mid_point] > target:
            high_index = mid_point - 1
        else:
            return mid_point
    return None

def exponential_search(ordered_list, target):
    if ordered_list[0] == target:
        return 0
    i = 1
    while i < len(ordered_list) and ordered_list[i] < target:
        i = i * 2
    return i // 2 + binary_search(ordered_list[i // 2: i], target)

unsorted_list = [1, 231234, 231, 21 ,2, 2131, 2312, 212, 2, 2, 3, 4, 5, 7]
print(linear_search(unsorted_list, 4))
sorted_list = sorted(unsorted_list)
print(ordered_ls(sorted_list, 1))
print(binary_search_recursive(sorted_list, 0, len(sorted_list) - 1, 1))
result = binary_search_iter(sorted_list, 2312)
print(binary_search_iter(sorted_list, 231234))
print(interpolation_search(sorted_list, 2312) == result)
print(exponential_search(sorted_list, 2312) == result)

