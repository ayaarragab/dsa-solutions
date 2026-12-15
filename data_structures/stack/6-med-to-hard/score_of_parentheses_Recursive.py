class Solution(object):
    def scoreOfParentheses(self, s):
        """
        :type s: str
        :rtype: int
        """
        stk = [0]
        for c in s:
            if c == "(":
                stk.append(0)
            else:
                value = max(stk.pop() * 2, 1)
                stk[-1] += value
        return stk.pop()