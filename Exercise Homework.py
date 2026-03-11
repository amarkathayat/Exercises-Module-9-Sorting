import random
import time

numbers = [random.randint(1, 1000) for i in range(300)]

def shell_sort(arr):
    arr = arr[:]
    gap = len(arr) // 2
    while gap > 0:
        for i in range(gap, len(arr)):
            temp = arr[i]
            j = i
            while j >= gap and arr[j-gap] > temp:
                arr[j] = arr[j-gap]
                j = j - gap
            arr[j] = temp
        gap = gap // 2
    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    middle = len(arr) // 2
    left = merge_sort(arr[:middle])
    right = merge_sort(arr[middle:])
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result += left[i:]
    result += right[j:]
    return result

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = []
    right = []
    middle = []
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x > pivot:
            right.append(x)
        else:
            middle.append(x)
    return quick_sort(left) + middle + quick_sort(right)

start = time.perf_counter()
a = shell_sort(numbers)
end = time.perf_counter()
print("Shell Sort time:", end - start)
print(a)

start = time.perf_counter()
b = merge_sort(numbers)
end = time.perf_counter()
print("Merge Sort time:", end - start)
print(b)

start = time.perf_counter()
c = quick_sort(numbers)
end = time.perf_counter()
print("Quick Sort time:", end - start)
print(c)