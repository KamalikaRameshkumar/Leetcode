# Last updated: 12/31/2026, 4:05:42 PM
1
2class Solution(object):
3    def trap(self, height):
4
5        n = len(height)
6
7        leftMax = [0] * n
8        rightMax = [0] * n
9
10        leftMax[0] = height[0]
11
12        for i in range(1, n):
13            leftMax[i] = max(leftMax[i-1], height[i])
14
15        rightMax[n-1] = height[n-1]
16
17        for i in range(n-2, -1, -1):
18            rightMax[i] = max(rightMax[i+1], height[i])
19
20        total = 0
21
22        for i in range(n):
23            water = min(leftMax[i], rightMax[i]) - height[i]
24            total += water
25
26        return total
27