class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=[]
        #we keep one number frozen and then move the other three numbers to see if the sum is 0.
        #First we sort the array to apply two sum since index does not matter numbers do in this one
        nums.sort()
        #[-4, -1, -1, 0, 1, 2]
        #print(nums)
        #i=0
        #j=i+1
        #k=len(nums)-1
        for i in range(len(nums)):
            # I know i am getting this condition wrong all I want is that duplicate pairs should be ignored
            if i > 0 and nums[i] == nums[i-1]:
                continue
            j=i+1
            k=len(nums)-1
           # I know i am getting this condition wrong all I want is that tduplicate pairs should be ignored
            if i > 0 and nums[i] == nums[i-1]:
                i+=1
            #target= nums[i] + nums[j] +nums[k]
            
            while(j<k):
                target= nums[i] + nums[j] +nums[k]
                #-4 -1 2 -3
                #print(nums[i], nums[j],nums[k], target)
                if(target==0):
                    res.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1
                    #the below logic was not written by me mistake 5
                    while j < k and nums[j] == nums[j-1]:
                        j+=1
                    while j < k and nums[k] == nums[k+1]:
                        k-=1
                elif(target>0):
                    #we need a smaller number
                    k-=1
                elif(target<0):
                    #we need a bigger number
                    j+=1
                

        return res

        #mistakes: 1. Miss you put the while loop outside the for loop :)
        #mistake 2: 2. Dont try to remember the logic, you were checking if j and j+1 numbers are the same while i was the constant so you sould hvae checked if that is same to avoid the same pairs
        #mistake 3: you were returning as soon as the pair was found and the loop was breaking but you fixued it yourself
        #mistake 4: Skipping duplicate outer elements: In Python for loops, doing i += 1 inside for i in range(...) does not skip the current iteration because i gets overwritten on the next step. Instead, use continue to skip duplicate values of nums[i]
        # if i > 0 and nums[i] == nums[i-1]:
        #        i+=1 this should have continue not i+=1
        #mistake 5:Skipping duplicate inner elements: When a valid triplet is found (target == 0), subsequent duplicates for nums[j] and nums[k] were not skipped, leading to duplicate triplets in the output. Adding loops to advance j and k past identical values resolves this.
