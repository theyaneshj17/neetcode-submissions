class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
        seat1= None
        seat2=None
        count1=0
        count2=0

        for i in range(len(nums)):
            
            if nums[i] == seat1:
                count1+=1
            elif nums[i] == seat2:
                count2+=1
            elif count1 ==0:
                seat1= nums[i]
                count1=1
            elif count2 ==0:
                seat2= nums[i]
                count2=1
            else:
                count1-=1
                count2-=1
        
        result=[]
        n=len(nums)
        total1=0
        total2=0
        for i in range(len(nums)):
            if nums[i]==seat1:
                total1+=1
            elif nums[i]==seat2:
                total2+=1

        if total1> n/3:
            result.append(seat1)
        if total2>n/3:
            result.append(seat2)

        return result