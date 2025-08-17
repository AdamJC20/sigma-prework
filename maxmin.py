#Iterates through list storing current largest number in 'max'
def max(list):
    max = list[0]
    for n in list:
        if n > max:
            max = n
    return max

#Iterates through list storing current smallest number in 'min'
def min(list):
    min = list[0]
    for n in list:
        if n < min:
            min = n
    return min

#Prints maximum and minimum values of number list
def print_minmax(list):
    print([min(list),max(list)])

#Testing with examples specified in task
test_1 = [2, 4, 1, 0, 2, -1]
test_2 = [20, 50, 12, 6, 14, 8]
test_3 = [100, -100]
tests = [test_1, test_2, test_3]

for test in tests:
    print_minmax(test)
