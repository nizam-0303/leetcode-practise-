class Solution(object):
    def subtractProductAndSum(self, n):
        sum=0
        product=1
        while n:
            r=n%10

            sum+=r
            product*=r

            n//=10
        return product-sum
        