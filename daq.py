"""
Murat Çağrı Kara
"""
# merge_sort
def merge(half_a, half_b):
    i = j = 0
    sorted_list = []
    while i < len(half_a) and j < len(half_b):
        if half_a[i] <= half_b[j]:
            sorted_list += [half_a[i]]
            i = i + 1
        else:
            sorted_list += [half_b[j]]
            j = j + 1
    while i < len(half_a):
        sorted_list += [half_a[i]]
        i = i + 1
    while j < len(half_b):
        sorted_list += [half_b[j]]
        j = j + 1
    return sorted_list

def merge_sort(unsorted_list):
    if len(unsorted_list) == 1:
        return unsorted_list

    mid_point = len(unsorted_list) // 2
    first_half = unsorted_list[:mid_point]
    second_half = unsorted_list[mid_point:]

    half_a = merge_sort(first_half)
    half_b = merge_sort(second_half)

    return merge(half_a, half_b)

unsorted_list = [1, 231234, 231, 21 ,2, 2131, 2312, 212, 2, 2, 3, 4, 5, 7]
sorted_list = merge_sort(unsorted_list)
print(sorted_list)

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