from random import randint

nums = [randint(1, 20) for _ in range(10)]



def insertion_sort(arr):
    for i in range(1, len(arr)):

        key = nums[i]
        j = i - 1

        while  j >= 0 and key < nums[j]:

            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] =  key


print(*nums)

insertion_sort(nums)


print(nums)