def median_of_medians(unsorted_list, k = 5):
    sublists = [unsorted_list[j:j+k] for j in range(0, len(unsorted_list), k)]
    medians = []
    for sublist in sublists:
        medians.append(sorted(sublist)[len(sublist)//2])

    if len(medians) <= k:
        return sorted(medians)[len(medians)//2]
    else:
        return median_of_medians(medians, k)

def partition(unsorted_list, first, last):
    median = median_of_medians(unsorted_list[first:last + 1], 5)
    median_index = unsorted_list[first:last + 1].index(median) + first

    unsorted_list[first], unsorted_list[median_index] = unsorted_list[median_index], unsorted_list[first]
    left, right = first + 1, last

    while True:
        while left <= right and unsorted_list[left] <= median:
            left += 1
        while left <= right and unsorted_list[right] >= median:
            right -= 1
        if left <= right:
            unsorted_list[left], unsorted_list[right] = unsorted_list[right], unsorted_list[left]
        else:
            break

    unsorted_list[right], unsorted_list[first] = unsorted_list[first], unsorted_list[right]
    return right

def deterministic_select(unsorted_list, first, last, k):
    if first == last:
        return unsorted_list[first]
    pivot_index = partition(unsorted_list, first, last)
    if pivot_index == k:
        return unsorted_list[pivot_index]
    elif pivot_index < k:
        return deterministic_select(unsorted_list, pivot_index + 1, last, k)
    elif pivot_index > k:
        return deterministic_select(unsorted_list, first, pivot_index - 1, k)

unsorted_list = [1, 231234, 231, 21 ,2, 2131, 2312, 212, 2, 2, 3, 4, 5, 7]
result = deterministic_select(unsorted_list, 0, len(unsorted_list) - 1, 8)
print("Final result:", result)