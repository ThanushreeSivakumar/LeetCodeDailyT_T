class Solution(object):
    def stoneGame(self, piles):
        """
        :type piles: List[int]
        :rtype: bool
        """
        a = sum(piles[::2])
        b = sum(piles[1::2])
        c = sum(piles[::-1][::2])
        d = sum(piles[::-1][1::2])
        return not (a < b and c < d)

        