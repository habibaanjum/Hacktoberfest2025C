class Solution(object):
    def getWordsInLongestSubsequence(self, words, groups):
        """
        :type words: List[str]
        :type groups: List[int]
        :rtype: List[str]
        """
        n = len(words)
        
        def hamming_distance(w1, w2):
            return sum(c1 != c2 for c1, c2 in zip(w1, w2))
        
        dp = [1]*n       # longest subsequence length ending at i
        prev = [-1]*n    # previous index for reconstruction
        
        for i in range(n):
            for j in range(i):
                if (groups[i] != groups[j] and
                    len(words[i]) == len(words[j]) and
                    hamming_distance(words[i], words[j]) == 1):
                    if dp[j] + 1 > dp[i]:
                        dp[i] = dp[j] + 1
                        prev[i] = j
        
        # Find index of max dp
        max_len = max(dp)
        idx = dp.index(max_len)
        
        # Reconstruct subsequence
        res = []
        while idx != -1:
            res.append(words[idx])
            idx = prev[idx]
        
        return res[::-1]
