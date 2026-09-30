class Solution(object):
    def asteroidCollision(self, asteroids):
        """
        :type asteroids: List[int]
        :rtype: List[int]
        """
        stk = []
        for n in asteroids:
            while stk and n < 0 < stk[-1]:
                if stk[-1] < -n:
                    stk.pop()
                    continue
                elif stk[-1] == -n:
                    stk.pop()
                break
            else:
                stk.append(n)
        return stk

sol = Solution()

print(sol.asteroidCollision([-2,-2,1,-2]))
print(sol.asteroidCollision([3,5,-6,2,-1,4]))
print(sol.asteroidCollision([8,-8]))