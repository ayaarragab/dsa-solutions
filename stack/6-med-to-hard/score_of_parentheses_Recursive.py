class Solution(object):
    def scoreOfParentheses(self, s):
        """
        :type s: str
        :rtype: int
        """
        self.i = 0
        def get_score():
            score = 0
            while self.i < len(s) and s[self.i] != ")":
                self.i += 1
                inner_score = get_score()
                score += max(2 * inner_score, 1)
            self.i += 1
            return score
        return get_score()