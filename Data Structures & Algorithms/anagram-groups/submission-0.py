class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_store = dict()

        for item in strs:
            sorted_item = "".join(sorted(item))  #sorted(item)
            if sorted_item not in anagram_store:
                anagram_store[sorted_item] = []
            anagram_store[sorted_item].append(item)

        # grouped_anagrams = List[List[str]]
        grouped_anagrams: List[List[str]] = []
        for val in anagram_store.values():
            grouped_anagrams.append(val)

        return grouped_anagrams

