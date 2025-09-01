# binary search
def binary_search(sorted_array, start, end, target):
    if start == end:
        if sorted_array[start] == target:
            return start
        else:
            return -1
    mid_point = (end + start) // 2
    if sorted_array[mid_point] < target:
        return binary_search(sorted_array, mid_point + 1, end, target)
    elif sorted_array[mid_point] > target:
        return binary_search(sorted_array, start, mid_point - 1, target)
    elif sorted_array[mid_point] == target:
        return mid_point

sorted_array = [1, 2, 2, 2, 3, 3, 4, 5, 7, 21, 212, 231, 2131, 2312, 231234]
idx = binary_search(sorted_array, 0, len(sorted_array) - 1, 213)
print(213, idx)