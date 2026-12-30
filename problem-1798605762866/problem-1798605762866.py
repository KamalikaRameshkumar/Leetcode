# Last updated: 12/30/2026, 10:12:42 AM
1class Solution(object):
2    def missingNumber(self, nums):
3        nums.sort()
4        for i in range(len(nums)):
5            if nums[i]!=i:
6                return i
7        return len(nums)