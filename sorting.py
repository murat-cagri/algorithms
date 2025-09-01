def bubble_sort(unsorted_list):
    for i in range(1, len(unsorted_list) - 1):
        for j in range(len(unsorted_list) - i):
            if unsorted_list[j] > unsorted_list[j + 1]:
                unsorted_list[j], unsorted_list[j + 1] = unsorted_list[j + 1], unsorted_list[j]
    return unsorted_list

def insertion_sort(unsorted_list):
    for cur in range(1, len(unsorted_list)):
        idx = cur - 1
        temp_value = unsorted_list[cur]
        while idx >= 0 and unsorted_list[idx] > temp_value:
            unsorted_list[idx + 1] = unsorted_list[idx]
            idx = idx - 1
        unsorted_list[idx + 1] = temp_value
    return unsorted_list

def selection_sort(unsorted_list):
    for j in range(len(unsorted_list) - 1):
        minimum_idx = j
        for idx in range(j + 1, len(unsorted_list)):
            if unsorted_list[minimum_idx] > unsorted_list[idx]:
                minimum_idx = idx
        unsorted_list[j], unsorted_list[minimum_idx] = unsorted_list[minimum_idx], unsorted_list[j]
    return unsorted_list

def partition(unsorted_list, start, end):
    pivot = unsorted_list[start]
    i = start
    j = end
    while True:
        while i < j and unsorted_list[j] >= pivot:
            j = j - 1
        while i < j and unsorted_list[i] <= pivot:
            i = i + 1
        if i < j:
            unsorted_list[i], unsorted_list[j] = unsorted_list[j], unsorted_list[i]
        else:
            break


    unsorted_list[i], unsorted_list[start] = unsorted_list[start], unsorted_list[i]
    return i

def quick_sort(unsorted_list, start, end):
    if start >= end:
        return
    else:
        pivot = partition(unsorted_list, start, end)
        quick_sort(unsorted_list, start, pivot - 1)
        quick_sort(unsorted_list, pivot + 1, end)

unsorted_list = [1, 231234, 231, 21 ,2, 2131, 2312, 212, 2, 2, 3, 4, 5, 7]
print(bubble_sort(unsorted_list = [1, 231234, 231, 21 ,2, 2131, 2312, 212, 2, 2, 3, 4, 5, 7]))
print(insertion_sort(unsorted_list = [1, 231234, 231, 21 ,2, 2131, 2312, 212, 2, 2, 3, 4, 5, 7]))
print(selection_sort(unsorted_list = [1, 231234, 231, 21 ,2, 2131, 2312, 212, 2, 2, 3, 4, 5, 7]))
quick_sort(unsorted_list, 0, len(unsorted_list)-1)
print(unsorted_list)