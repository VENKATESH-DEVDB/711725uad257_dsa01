def search_insert(nums, target):
    low, high = 0, len(nums)

    while low < high:
        mid = (low + high) // 2

        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid

    return low


print(search_insert([1, 3, 5, 6], 5))
print(search_insert([1, 3, 5, 6], 2))
print(search_insert([1, 3, 5, 6], 7))
print(search_insert([1, 3, 5, 6], 0))