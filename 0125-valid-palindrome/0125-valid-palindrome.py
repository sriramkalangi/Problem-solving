class Solution:
    def isPalindrome(self, s: str) -> bool:
        k=""
        for ch in s:
            if ch.isalnum():
                k+=ch.lower()
        return k==k[::-1]       