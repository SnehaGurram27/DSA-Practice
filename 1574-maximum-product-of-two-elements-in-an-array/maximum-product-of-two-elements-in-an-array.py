class Solution(object):
    def maxProduct(self, nums):
       largest = 0
       second_largest = 0

       for i in nums:
        if i > largest:
            second_largest = largest
            largest = i

        elif i > second_largest:
            second_largest = i

       ans = (largest - 1) * (second_largest - 1)

       return ans