class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
#         # time - O(len(s) + len(t))
#         # space - O(1) since we have at most 26 different characters.

        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1

        for val in count:
            if val != 0:
                return False
        return True

# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if len(s) != len(t):
#             return False

#         # Using sorting, 
#         # time - O(nlogn) where n is max(len(s), len(t))
#         # space - O(1) or O(n) based on sorting algo
#         s1 = sorted(s)
#         s2 = sorted(t)

#         if s1 == s2:
#             return True
        
#         return False

#         # Using dict, 
#         # time - O(len(s) + len(t))
#         # space - O(1) since we have at most 26 different characters.

#         # freq1 = dict()
#         # freq2 = dict()
#         # for c in s:
#         #     if c in freq1:
#         #         freq1[c] = freq1[c]+1
#         #     else:
#         #         freq1[c] = 1

#         # for c in t:
#         #     if c in freq2:
#         #         freq2[c] = freq2[c]+1
#         #     else:
#         #         freq2[c] = 1

#         # if len(freq1) != len(freq2):
#         #     return False

#         # for key in freq1:
#         #     if key not in freq2 or freq1[key] != freq2[key]:
#         #         return False

#         return True
