class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        i = j = 0
        final_arr = []
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                final_arr.append(nums1[i])
                i += 1
            else:
                final_arr.append(nums2[j])
                j += 1
            
        while i < len(nums1):
            final_arr.append(nums1[i])
            i += 1
        
        while j < len(nums2):
            final_arr.append(nums2[j])
            j += 1

        total = len(final_arr)
        mid = total//2
        res = 0

        if total%2 == 0:
            a = final_arr[mid]
            b = final_arr[mid-1]
            res = (a + b)/2
        
        else:
            res = final_arr[mid]
            
        return res