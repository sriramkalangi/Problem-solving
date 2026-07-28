class Solution:

  def smallestPalindrome(self, s: str) -> str:
    n = len(s)

    # Sort the first half to get the smallest prefix
    first_half = "".join(sorted(s[: n // 2]))

    # Identify the middle character if the length is odd
    mid = s[n // 2] if n % 2 != 0 else ""

    # Combine first half, middle character, and the reversed first half
    return first_half + mid + first_half[::-1]