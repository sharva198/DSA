#Q2  Write a program to accept array elements from user and write a quick sort function to sort the array elements
partitions = 0
comparisons = 0

def quick_sort(arr):
    global partitions, comparisons

    if len(arr) <= 1:
        return arr

    partitions += 1
    pivot = arr[len(arr) // 2]

    left = []
    middle = []
    right = []

    for x in arr:
        comparisons += 1
        if x < pivot:
            left.append(x)
        else:
            comparisons += 1
            if x == pivot:
                middle.append(x)
            else:
                right.append(x)

    return quick_sort(left) + middle + quick_sort(right)


n = int(input("enter your number of elements: "))
arr = [int(input(f"Element {i + 1}: ")) for i in range(n)]

sorted_arr = quick_sort(arr)
print("Sorted:", sorted_arr)
print("Number of partitions:", partitions)
print("Number of comparisons:", comparisons)
