# Time Complexity: O(logn)
# Space Complexity: O(logn)
# In the future, I will attempt this question again using only math operations to achieve O(1) space complexity
class Solution:
    def reverse(self, x: int) -> int:
        if x < 0:
            x = str(x * -1)
            x = x[::-1]
            x = int(x) * -1
        else:
            x = str(x)
            x = x[::-1]
            x = int(x)
        if x > -2**31 and x < 2**31 - 1:
            return x
        return 0
