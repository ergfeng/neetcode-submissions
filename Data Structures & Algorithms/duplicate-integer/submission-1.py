#this solution takes advantage of the list to set conversion in python. if any smaller, then duplicates exist in the list. O(n) runtime
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_set = set(nums) #O(n) operation
        if(len(nums_set) != len(nums)):
            return True
        else:
            return False