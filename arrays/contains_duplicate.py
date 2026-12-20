# Time Complexity: O(n)
# Space Complexity: O(n)
class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        numsSeen = {}
        for num in nums:
            if num in numsSeen:
                return True
            numsSeen[num] = num
        return False
