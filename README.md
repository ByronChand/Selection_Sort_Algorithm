# Selection Sort Algorithm

## Overview

This project contains an implementation of the **Selection Sort** algorithm in Python. Selection Sort is a simple, comparison-based sorting algorithm that works by repeatedly finding the minimum element from the unsorted portion of a list and swapping it with the first unsorted element.

The algorithm continues this process until the entire list is sorted in **ascending order**.

---

## Features

* Sorts a list **in place** without creating a new list.
* Does **not** use Python’s built-in `sort()` or `sorted()` methods.
* Works with lists of integers of any size.
* Demonstrates the **basic principles of sorting algorithms**, making it ideal for learning and teaching purposes.

---

## How It Works

1. Start with the first element of the list, assuming it is the minimum.
2. Traverse the remaining unsorted portion of the list to find the actual smallest element.
3. Swap the smallest element found with the first element of the unsorted portion.
4. Move the boundary of the sorted portion one element forward.
5. Repeat steps 1–4 until the entire list is sorted.

### Example

```python
arr = [33, 1, 89, 2, 67, 245]
selection_sort(arr)
print(arr)  # Output: [1, 2, 33, 67, 89, 245]
```

---

## Function Definition

```python
def selection_sort(arr):
    """
    Sorts a list using the Selection Sort algorithm in ascending order.

    Parameters:
    arr (list): The list of elements to be sorted.

    Returns:
    list: The sorted list (in ascending order).
    """
    n = len(arr)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr
```

---

## Time and Space Complexity

* **Time Complexity:**

  * Best Case: O(n²)
  * Average Case: O(n²)
  * Worst Case: O(n²)
    Selection Sort always scans the remaining unsorted elements, so even the best case requires n² comparisons.

* **Space Complexity:** O(1)
  The algorithm sorts the list in place, so it only requires a constant amount of extra memory.

---

## Use Cases

* Educational purposes to **teach sorting algorithms** and algorithmic thinking.
* Small lists where simplicity is more important than efficiency.
* Situations where **memory usage must be minimal**.

---

## Limitations

* Inefficient for **large datasets** due to its quadratic time complexity.
* Not stable by default (does not maintain the relative order of equal elements).

---

## Example Usage

```python
# Sorting a small list of integers
numbers = [5, 16, 99, 12, 567, 23, 15, 72, 3]
sorted_numbers = selection_sort(numbers)
print(sorted_numbers)
# Output: [3, 5, 12, 15, 16, 23, 72, 99, 567]
```

---

This implementation demonstrates the fundamentals of **in-place sorting** and provides a clear example of how **selection sort operates step by step**.