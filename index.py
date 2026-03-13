m = input()
kth_small = int(input())
n = m.split(',')

list_a = []
for i in n:
    list_a += [int(i)]

small_list = sorted(list_a)
kth_small_number = small_list[kth_small-1]
print(kth_small_number)

# k th smallest number in a list of numbers.
# The code takes a comma-separated string of numbers as input,
# converts it into a list of integers, sorts the list,
# and then retrieves the k-th smallest number based on the user's input.