class Solution(object):
    def countCharacters(self, words, chars):
        """
        :type words: List[str]
        :type chars: str
        :rtype: int
        """
        total_length = 0
        for word in words:
            for char in set(word):
                if word.count(char) > chars.count(char):
                    break
            else:
                total_length += len(word)       
        return total_length