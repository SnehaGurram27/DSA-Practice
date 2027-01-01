class Solution(object):
    def thirdMax(self, nums):
        largest = None
        second_largest = None
        third_largest = None

        for i in nums:

            if i == largest or i == second_largest or i == third_largest:
                continue

            if largest is None or i > largest:
                third_largest = second_largest
                second_largest = largest
                largest = i

            elif second_largest is None or i > second_largest:
                third_largest = second_largest
                second_largest = i

            elif third_largest is None or i > third_largest:
                third_largest = i

        if third_largest is not None:
            return third_largest
        else:
            return largest