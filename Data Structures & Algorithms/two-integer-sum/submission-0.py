class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # This approach is a hashmap approach
        seen = dict()

        for i, num in enumerate(nums):
            difference = target - num

            if difference in seen:
                return [seen[difference], i]

            seen[num] = i
    
    #    nums = sorted(nums) # Sort the array
#
    #    for i in range(len(nums)):
    #        
    #        for j in range(len(nums)):
    #            if j > target:
    #                pass
#
    #            if (nums[i] + nums[j]) == target and i != j:
    #                return [i, j]
            

# the worst case here is O(n^2) as we would iterate the list twice through all options.
# We can reduce this by trimming the numbers that we go over in nums.
# Assume that the list is sorted.
