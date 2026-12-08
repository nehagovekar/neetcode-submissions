class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unique_numbers= set(nums)
        #2,20,4,10,3,5
        cnt=0
        longest=0
        for i in range(len(nums)):
            if(nums[i]-1 not in unique_numbers):
                #for 2 cnt=1
                cnt=1
                #current=2
                current=nums[i]
                while(current+1 in unique_numbers):
                    #current+1= 3 present hence cnt now 2
                    #current+1=4 present hence cnt now 3
                    cnt+=1
                    current+=1 #current now becomes 3
            longest= max(cnt, longest)
        return longest
        