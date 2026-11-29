class Solution(object):
    def dominantIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        m = max(nums)
        i = nums.index(m)
        for n in nums:
            if n != m and m < 2*n:
                return -1
        return i
        