# Last updated: 12/29/2026, 3:53:46 PM
1class Solution(object):
2    def addDigits(self, num):
3        while num>9:
4            total=0
5            while num>0:
6                d=num%10
7                total+=d
8                num//=10
9            num=total
10        return num
11        