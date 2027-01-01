class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:


        def merge(arr,l,m, r):
            L= arr[l:m+1]
            R= arr[m+1:r+1]

            i,j=0,0
            k=l
            while i<len(L) and j<len(R):
                if L[i]<=R[j]:
                    arr[k]=L[i]
                    i+=1
                    k+=1
                else:
                    arr[k]=R[j]
                    j+=1
                    k+=1
            
            while i<len(L):
                arr[k]= L[i]
                i+=1
                k+=1
            while j<len(R):
                arr[k]=R[j]
                j+=1
                k+=1

            
            return arr

        
        def mergeSort(arr, l, r):
            if r-l+1 <=1:
                return arr
            
            m= (r+l)//2
            mergeSort(arr,l,m)
            mergeSort(arr,m+1,r)

            merge(arr,l, m, r)
        
            return arr
        
        return mergeSort(nums,0, len(nums)-1)