class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res=[]
        #-4,0,01,01,1,2,
        #if we are supposed to move 2 pointers here I can think of having sum of 2 numbers, target number is x that will sum to 0 and checking if that number is present in the list apart from the pointed numbers
        #Since this is not a sorted array, we can start with l and l+1
        l=0
        r=len(nums)-1

        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue

            l=i+1
            r=len(nums)-1

            while(l<r):
                target=nums[i]+nums[l]+nums[r]

                if(target>0):
                    r-=1
                elif(target<0):
                    l+=1
                else:
                    res.append([nums[i],nums[l], nums[r]])
                    l+=1
                    r-=1

                    while l<r and nums[l]==nums[l-1]:
                        l+=1
        return res

           




        

        