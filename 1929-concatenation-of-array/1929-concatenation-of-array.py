class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        l=[]
        for i in nums:
            l.append(i)
        for i in nums:
            l.append(i)
        return l
        