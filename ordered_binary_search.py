def ordered_binary_search(ordered_list, item, low=0, high=None):
    if high is None:
        high = len(ordered_list) -1

    if low > high:
        return False
    
    midpoint = (low + high) // 2
    
    if ordered_list[midpoint] == item:
        return True
    elif item < ordered_list[midpoint]:
        return ordered_binary_search(ordered_list, item, low, midpoint - 1)
    else:
        return ordered_binary_search(ordered_list, item, midpoint + 1, high)

print(ordered_binary_search([2, 7, 15, 20, 39, 43, 51, 64, 70, 88], 15))
print(ordered_binary_search([2, 7, 15, 20, 39, 43, 51, 64, 70, 88], 42))