def selection_sort(arr):
    """
    Sorts a list using the Selection Sort algorithm and returns the sorted list.
    
    Parameters:
    arr (list): The list of elements to be sorted.
    
    Returns:
    list: The sorted list (in ascending order).
    """
    n = len(arr)
    
    # Traverse through all elements of the list
    for i in range(n - 1):
        # Assume the current position is the minimum
        min_index = i
        
        # Find the smallest element in the unsorted portion
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j  # Update the index of the smallest element
        
        # Swap the found minimum element with the first unsorted element
        arr[i], arr[min_index] = arr[min_index], arr[i]
    
    # Return the sorted list
    return arr

# Test cases
print(selection_sort([33, 1, 89, 2, 67, 245]))  
# Output: [1, 2, 33, 67, 89, 245]

print(selection_sort([5, 16, 99, 12, 567, 23, 15, 72, 3]))  
# Output: [3, 5, 12, 15, 16, 23, 72, 99, 567]

print(selection_sort([1, 4, 2, 8, 345, 123, 43, 32, 5643, 63, 123, 43, 2, 55, 1, 234, 92]))  
# Output: [1, 1, 2, 2, 4, 8, 32, 43, 43, 55, 63, 92, 123, 123, 234, 345, 5643]
