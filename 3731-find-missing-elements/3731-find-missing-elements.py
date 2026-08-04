class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        nums_set=set(nums)
        max_val,min_val=max(nums),min(nums)
        return [x for x in range(min_val,max_val+1) if x not in nums_set ] 
        