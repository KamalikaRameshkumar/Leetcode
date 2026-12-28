# Last updated: 12/28/2026, 2:47:48 PM
1class Solution(object):
2    def isPalindrome(self, s):
3        s=s.lower()
4        s=''.join(ch for ch in s if ch.isalnum())
5        left=0
6        right=len(s)-1
7        while left<right:
8            if s[left]!=s[right]:
9                return False
10            left+=1
11            right-=1
12        return True
13
14