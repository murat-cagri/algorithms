mylist = [1, 4, 2, 6, 9 ,5]
num = ''
def max_idx(unordered_list):
    max_number_idx = 0
    for idx in range(len(unordered_list)):
        if unordered_list[max_number_idx] < unordered_list[idx]:
            max_number_idx = idx
    return max_number_idx

while mylist:
    idx = max_idx(mylist)
    num += str(mylist[idx])
    mylist.pop(idx)

print(num)


