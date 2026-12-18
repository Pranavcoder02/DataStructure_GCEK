
# Sorting Algorithms

def bubble_sort(a):
    n = len(a)
    for i in range(n):
        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a


def selection_sort(a):
    for i in range(len(a)):
        minimum = i
        for j in range(i + 1, len(a)):
            if a[j] < a[minimum]:
                minimum = j
        a[i], a[minimum] = a[minimum], a[i]
    return a


def insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = key

    return a


def merge_sort(a):
    if len(a) <= 1:
        return a

    mid = len(a) // 2

    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    result = []

    while left and right:
        if left[0] < right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))

    return result + left + right


def quick_sort(a):
    if len(a) <= 1:
        return a

    pivot = a[0]

    left = [x for x in a[1:] if x <= pivot]
    right = [x for x in a[1:] if x > pivot]

    return quick_sort(left) + [pivot] + quick_sort(right)


# Main Program

while True:
    print("\n--- SORTING ALGORITHMS ---")
    print("1. Bubble Sort")
    print("2. Selection Sort")
    print("3. Insertion Sort")
    print("4. Merge Sort")
    print("5. Quick Sort")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 6:
        print("Program ended")
        break

    if choice not in range(1, 6):
        print("Invalid choice")
        continue

    a = list(map(int, input("Enter numbers: ").split()))

    if choice == 1:
        result = bubble_sort(a)
    elif choice == 2:
        result = selection_sort(a)
    elif choice == 3:
        result = insertion_sort(a)
    elif choice == 4:
        result = merge_sort(a)
    else:
        result = quick_sort(a)

    print("Sorted array:", result)
