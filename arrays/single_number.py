# Time Complexity: O(n)
# Space Complexity: O(n)
# In the future, I will attempt to redo this question with optimized space complexity
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        numsSeen = Counter(nums)
        for num in nums:
            if numsSeen[num] == 1:
                return num
        return
