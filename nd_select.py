def partition(unsorted_array, start, end):
    if unsorted_array:
        pivot = unsorted_array[start]
        start_idx, end_idx = start + 1, end
        while True:
            while start_idx <= end_idx and unsorted_array[start_idx] <= pivot:
                start_idx += 1
            while start_idx <= end_idx and unsorted_array[end_idx] >= pivot:
                end_idx -= 1
            if start_idx <= end_idx:
                unsorted_array[start_idx], unsorted_array[end_idx] = unsorted_array[end_idx], unsorted_array[start_idx]
            else:
                break
        unsorted_array[end_idx], unsorted_array[start] =  unsorted_array[start], unsorted_array[end_idx]
        return end_idx
    return None


def k_smallest(unsorted_array, start, end, k):
    if start == end:
        return unsorted_array[start]

    pivot_index = partition(unsorted_array, start, end)
    if pivot_index == k:
        return unsorted_array[pivot_index]
    elif pivot_index > k:
        return k_smallest(unsorted_array, start, pivot_index - 1, k)
    else:
        return k_smallest(unsorted_array, pivot_index + 1, end, k)


