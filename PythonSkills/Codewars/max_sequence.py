def max_sequence(arr):
    max = 0
    sum = 0
    for i in arr:
        sum += i
        if sum < 0:
            sum = 0
        if sum > max:
            max = sum
    return max
