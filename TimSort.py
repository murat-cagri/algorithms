import random
def insertion_sort(unsorted_list):
    for j in range(1, len(unsorted_list)):
        idx = j
        target = unsorted_list[idx]
        while idx > 0 and unsorted_list[idx - 1] > target:
            unsorted_list[idx] = unsorted_list[idx - 1]
            idx -= 1
        unsorted_list[idx] = target
    return unsorted_list

def merge(arr1, arr2):
    i = j = 0
    sorted_part_array = []
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            sorted_part_array.append(arr1[i])
            i += 1
        elif arr1[i] > arr2[j]:
            sorted_part_array.append(arr2[j])
            j += 1
    while i < len(arr1):
        sorted_part_array.append(arr1[i])
        i += 1
    while j < len(arr2):
        sorted_part_array.append(arr2[j])
        j += 1
    return sorted_part_array

def TimSort(unsorted_list, run):
    for x in range(0, len(unsorted_list), run):
        unsorted_list[x: x + run] = insertion_sort(unsorted_list[x: x + run])
    run_size = run
    while run_size < len(unsorted_list):
        for x in range(0, len(unsorted_list), 2 * run_size):
            unsorted_list[x : x + 2 * run_size] = merge(unsorted_list[x : x + run_size], unsorted_list[x + run_size: x + 2 * run_size])
        run_size *= 2
    return unsorted_list

unsorted_list = []
for x in range(1000):
    unsorted_list.append(random.randint(1, 10000))
print(TimSort(unsorted_list, 4))