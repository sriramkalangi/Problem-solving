class Solution:
    def reverseVowels(self, s: str) -> str:
        k="AEIOUaeiou"
        s=list(s)
        left,rigth=0,len(s)-1
        while left< rigth:
            while left < rigth and s[left] not in k:
                left+=1
            while left < rigth and s[rigth] not in k:
                rigth-=1
            if left < rigth:
                s[left],s[rigth]=s[rigth],s[left]
                left+=1
                rigth-=1
        return "".join(s)
    