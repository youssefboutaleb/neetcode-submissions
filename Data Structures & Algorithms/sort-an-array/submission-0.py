class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        return self.tim_sort(nums)

    def insertion_sort(self,arr):
        # n-1 pass
        for left in range(1,len(arr)):
            element=arr[left]
            pos=left
            while pos>0 and arr[pos-1] > element:
                    pos-=1
            # shift from pos to left-1 to pos+1 to left
            arr[pos+1:left+1]=arr[pos:left]
            arr[pos]=element
        return arr
    
    def merge(self,left, right):
        if left is None:
            return right
        if right is None:
            return left
        i=0
        j=0
        arr=[]
        while i<len(left) and j<len(right):
            if left[i]>right[j]:
                arr.append(right[j])
                j+=1
            else :
                arr.append(left[i])
                i+=1
        if i<len(left):
            arr+=left[i:]
        elif j<len(right):
            arr+=right[j:]
        return arr

    def tim_sort(self,arr,min_run=2):
        # Initialize the minimum run size
        n= len(arr)
        for i in range(0,n,min_run):
            arr[i:min(i+min_run,n)]=self.insertion_sort(arr[i:min(i+min_run,n)])
        while min_run<n:
            for i in range(0,n,min_run*2):
                j= i+min_run
                k= min(i+min_run*2,n)
                arr[i:k]=self.merge(arr[i:j],arr[j:k])
            min_run*=2

        return arr
