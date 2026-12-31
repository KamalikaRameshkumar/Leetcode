# Last updated: 12/31/2026, 4:07:53 PM
1class Solution(object):
2    def wordBreak(self, s, wordDict):
3        dp = [False] * (len(s) + 1)
4        dp[0] = True
5        for i in range(1, len(s) + 1):
6            for word in wordDict:
7                if i >= len(word) and dp[i - len(word)]:
8                    if s[i-len(word):i] == word:
9                        dp[i] = True
10                        break
11        return dp[len(s)]
12 