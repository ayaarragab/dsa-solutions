class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        stk = []
        string = ''
        for c in s:
            if len(stk) and stk[-1] == c:
                stk.pop()
            else:
                stk.append(c)
        for c in stk:
            string += c
        return string

sol = Solution()
print(sol.removeDuplicates("azxxzy"))