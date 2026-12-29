class Solution(object):
    def merge(self, nums1, m, nums2, n):
        num3 = []
        i = 0
        j = 0
        while i < m and j < n:
             if nums1[i] <= nums2[j]:
                num3.append(nums1[i])
                i += 1
             else:
                num3.append(nums2[j])
                j += 1
                
        while i < m:
            num3.append(nums1[i])
            i += 1

        while j < n:
            num3.append(nums2[j])
            j += 1
        
        nums1[:] = num3
