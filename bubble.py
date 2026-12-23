def Bubble_Sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def Binary_Search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


n = int(input("enter number of elements: "))
arr = [int(input(f"Element {i + 1}: ")) for i in range(n)]

sorted_arr = Bubble_Sort(arr)
print("Sorted array:", sorted_arr)

target = int(input("Enter element to search: "))
pos = Binary_Search(sorted_arr, target)

if pos != -1:
    print(f"Found {target} at index {pos}")
else:
    print(f"{target} not found")
