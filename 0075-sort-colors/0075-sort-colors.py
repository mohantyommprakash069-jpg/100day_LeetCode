# class Solution(object):
#     def sortColors(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: None Do not return anything, modify nums in-place instead.
#         """
#         low = 0
#         high = len(nums)-1
#         mid = 0

#         while mid <= high:

#             if nums[mid] == 0:
#                 temp = nums[low]
#                 nums[low] = nums[mid]
#                 nums[mid] = temp

#                 low += 1
#                 mid += 1

#             elif nums[mid] == 1:
#                 mid += 1

#             else:
#                 temp = nums[mid]
#                 nums[mid] = nums[high]
#                 nums[high] = temp

#                 high -= 1
class Solution(object):
    def sortColors(self, nums):

        # n1 = 0
        # n2 = 0
        # n3 = 0

        # for i in range(len(nums)):
        #     if nums[i] == 0:
        #         n1 += 1
        #     elif nums[i] == 1:
        #         n2 += 1
        #     else:
        #         n3 += 1

        # k = 0

        # for i in range(len(nums)):
        #     if i < n1:
        #         nums[i] = 0
        #     elif i < n1 + n2:
        #         nums[i] = 1
        #     else:
        #         nums[i] = 2
        n1 = nums.count(0)
        n2 = nums.count(1)
        n3 = nums.count(2)
        for i in range(len(nums)):
            if i<n1:
                nums[i]=0
            elif i<n1+n2:
                nums[i]=1
            else:
                nums[i]=2
        