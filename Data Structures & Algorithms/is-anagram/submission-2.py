class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s1 = sorted(s)
        s2 = sorted(t)

        if s1 == s2:
            return True
        
        return False

        # Using dict, 
        # time - O(n) where n is max(len(s), len(t))
        # space - O(2n)

        # freq1 = dict()
        # freq2 = dict()
        # for c in s:
        #     if c in freq1:
        #         freq1[c] = freq1[c]+1
        #     else:
        #         freq1[c] = 1

        # for c in t:
        #     if c in freq2:
        #         freq2[c] = freq2[c]+1
        #     else:
        #         freq2[c] = 1

        # if len(freq1) != len(freq2):
        #     return False

        # for key in freq1:
        #     if key not in freq2 or freq1[key] != freq2[key]:
        #         return False

        return True
