class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left_index = 0
        max_length = 0
        char_index = {}

        for right_index, char in enumerate(s):
            if char in char_index:
                left_index = max(char_index[char] + 1, left_index)

            max_length = max(right_index - left_index + 1, max_length)
            char_index[char] = right_index

        return max_length

