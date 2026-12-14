class Solution(object):
    def fib(self, n):
        if n <= 1:
            return n
        p2, p1 = 0, 1
        for i in range(2, n + 1):
            curr = p1 + p2
            p2, p1 = p1, curr
        return p1