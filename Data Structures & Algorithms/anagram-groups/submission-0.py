class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_groups = dict() # Takes care of the word matching
        result = []             # Returns final list containing list[words]

        for word in strs:
            sorted_word = ''.join(sorted(word))
            
            if sorted_word not in anagram_groups:
                anagram_groups[sorted_word] = [word]
            else:
                anagram_groups[sorted_word].append(word)
        
        return list(anagram_groups.values()) # type cast for compatibility

        
        