# Last updated: 12/30/2026, 3:20:38 PM
1class Solution(object):
2    def twoSum(self, nums, target):
3        left=0
4        right=len(nums)-1
5        while left<right:
6            total=nums[left]+nums[right]
7            if total==target:
8                return [left+1,right+1]
9            elif total<target:
10                left+=1
11            elif total>target:
12                right-=1
13        return -1