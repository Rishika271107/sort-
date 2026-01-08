def is_sorted(nums):
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            return False
    return True

# Example
nums = [1, 9, 6, 8, 5, 4, 0]
print(is_sorted(nums))
