class Solution(object):
    def mapWordWeights(self, words, weights):
        """
        :type words: List[str]
        :type weights: List[int]
        :rtype: str
        """
        res = ""
        for word in words:
            total = sum(weights[ord(ch) - ord('a')] for ch in word)
            res += chr(122 - (total % 26))
        return res
        