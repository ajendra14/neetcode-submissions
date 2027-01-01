class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        p1 = m+n-1
        m=m-1
        n=n-1

        while m>=0 and n>=0:
            if nums1[m]>nums2[n]:
                nums1[p1] = nums1[m]
                p1 -= 1
                m -= 1
            else:
                nums1[p1]=nums2[n]
                p1 -=1
                n -=1
        
        while n>=0:
            nums1[p1]=nums2[n]
            n-=1
            p1-=1
