class Solution(object):
    def stoneGame(self, piles):
        """
        :type piles: List[int]
        :rtype: bool
        """
        asum = 0
        bsum = 0
        for i in range(0,len(piles)-1,2):
            asum = asum + piles[i]
            bsum = bsum + piles[i+1]
        pilesrev = piles[::-1]
        asum1 = 0
        bsum1 = 0
        for i in range(0,len(pilesrev)-1,2):
            asum1 = asum1 + pilesrev[i]
            bsum1 = bsum1 + pilesrev[i+1]
        if asum < bsum and asum1 < bsum1 :
            return False
        return True

        