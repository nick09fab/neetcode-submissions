class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close_to_open = { 
            ")": "(",
            "]": "[",
            "}": "{"
            }
        for c in s:
            if c in close_to_open:
                if (not stack ) or (close_to_open[c] != stack.pop()):
                    return False
            else:
                stack.append(c)
            
        return True if not stack else False