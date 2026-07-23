class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        result="".join(map(str, digits))
        k=int(result) + 1
        m=list(map(int, str(k)))
        return m        