class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0 # right iterator defined in loop
        max_length = 0
        char_index = {}

        for right in range(len(s)):
            if s[right] in char_index:
                left = max(char_index[s[right]]+1, left)
            
            max_length = max(max_length, right - left + 1)
            char_index[s[right]] = right

        return max_length
