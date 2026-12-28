class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        def sink(i, size):

            while True:
                biggest =i
                left = 2*i+1
                right =2*i+2

                if left < size and nums[left]> nums[biggest]:
                    biggest =left

                if right < size and nums[right]> nums[biggest]:
                    biggest = right

                if biggest == i:
                    return

                nums[i], nums[biggest]=nums[biggest],nums[i]
                i=biggest

        n = len(nums)

        for i in range (n//2 -1,-1,-1):
            sink(i, n)

        for end in range(n-1, -1,-1):
            nums[0], nums[end]=nums[end], nums[0]
            sink(0, end)

        return nums



            
        

