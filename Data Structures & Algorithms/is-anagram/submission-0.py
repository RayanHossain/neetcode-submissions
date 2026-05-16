class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Taking care of the base case
        if len(s) != len(t):
            return False
        
        # Comparison if base case fails
        num_of_letters_1 = dict()
        num_of_letters_2 = dict()
        
        for i in range(len(s)):
            curr_s = s[i]
            curr_t = t[i]
            
            # Update the count for the characters in s
            if curr_s in num_of_letters_1:
                num_of_letters_1[curr_s] += 1
            else:
                num_of_letters_1[curr_s] = 1
                
            # Update the count for the characters in t
            if curr_t in num_of_letters_2:
                num_of_letters_2[curr_t] += 1
            else:
                num_of_letters_2[curr_t] = 1
        
        # If both dictionaries are equal, s and t are anagrams
        return num_of_letters_1 == num_of_letters_2
