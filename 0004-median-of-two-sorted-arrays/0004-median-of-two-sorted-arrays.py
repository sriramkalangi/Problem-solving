class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        c=sorted(nums1+nums2)
        k=len(c)
        if k%2==1:
            return c[k//2]
        else:
            return (c[k//2-1] + c[k//2])/2.0
        