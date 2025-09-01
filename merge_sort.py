def merge(left_a, right_a):
    i = j = 0
    new_list = []
    while i < len(left_a) and j < len(right_a):
        if left_a[i] <= right_a[j]:
            new_list.append(left_a[i])
            i = i + 1
        elif left_a[i] > right_a[j]:
            new_list.append(right_a[j])
            j = j + 1
    while i < len(left_a):
        new_list.append(left_a[i])
        i = i + 1
    while j < len(right_a):
        new_list.append(right_a[j])
        j = j + 1
    return new_list

def merge_sort(unsorted_array):
    if len(unsorted_array) == 1:
        return unsorted_array

    mid_point = len(unsorted_array) // 2
    left = unsorted_array[:mid_point]
    right = unsorted_array[mid_point:]

    left_a = merge_sort(left)
    right_a = merge_sort(right)

    return merge(left_a, right_a)

unsorted_list = [1, 231234, 231, 21 ,2, 2131, 2312, 212, 2, 2, 3, 4, 5, 7]
sorted_list = merge_sort(unsorted_list)
print(sorted_list)