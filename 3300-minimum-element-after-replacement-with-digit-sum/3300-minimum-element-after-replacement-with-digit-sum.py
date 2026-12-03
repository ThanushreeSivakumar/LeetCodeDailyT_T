class Solution(object):
    def minElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res = []
        for num in nums:
            res.append(sum(int(d) for d in str(num)))
        return min(res)

        