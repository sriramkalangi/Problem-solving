class Solution:
    def reverse(self, x: int) -> int:
        # Determine the sign of x
        sign = -1 if x < 0 else 1
        
        # Convert absolute value to string, reverse it, convert back to int, and reapply sign
        reversed_x = sign * int(str(abs(x))[::-1])
        
        # Check if the reversed integer is within 32-bit signed integer range [-2^31, 2^31 - 1]
        if reversed_x < -2**31 or reversed_x > 2**31 - 1:
            return 0
            
        return reversed_x