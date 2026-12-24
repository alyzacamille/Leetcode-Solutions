# Time Complexity: O(n)
# Space Complexity: O(1)
class Solution:
    def firstUniqChar(self, s: str) -> int:
        charsSeen = Counter(s)
        for i in range(len(s)):
            if charsSeen[s[i]] == 1:
                return i
        return -1
