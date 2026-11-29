class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {')': '(', '}': '{', ']': '['}

        for ch in s:
            if ch in mapping:  # closing bracket
                if not stack or stack.pop() != mapping[ch]:
                    return False
            else:  # opening bracket
                stack.append(ch)

        return not stack