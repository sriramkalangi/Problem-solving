class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left=0
        rigth=len(numbers)-1
        c_sum=0
        while left < rigth:
            c_sum=numbers[left]+numbers[rigth]
            if c_sum==target:
                return [left+1,rigth+1]
            elif c_sum>target:
                rigth-=1
            else:
                left+=1
                

        