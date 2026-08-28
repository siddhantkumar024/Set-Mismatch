class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        d={}
        for num in nums:
            if num not in d:
                d[num]=1
            else:
                d[num]+=1
        n=len(nums)
        p=[]
        i=1
        du=mi=None
        while i<n+1:
            if i in d and d[i]>1:
                print(i)
                du=i
                
            if i not in d :
                mi=i
            i+=1
                
        return [du,mi]

        
