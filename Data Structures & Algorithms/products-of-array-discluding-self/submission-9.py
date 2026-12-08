class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        1. Lets say since the product is everything except self so, nums[i] will be the product of product of numbers before and product of numbers after basically.
        2. Lets traverse through the list for i in nums, multiply only to the prefix numbers and save that in nums
        '''
        pre_product=1
        post_product=1
        prefix_list=[]
        postfix_list=[]
        res=[]
        for i in range(len(nums)):
            if(i==0):
                pre_product=1
            else:
                pre_product*=nums[i-1]
            prefix_list.append(pre_product)

        for j in range(len(nums)-1,-1,-1):
            if(j==(len(nums)-1)):
                post_product=1
            else:
                post_product*=nums[j+1]
            
            postfix_list.append(post_product)
        postfix_list.reverse()

        
        for i in range(len(nums)):
            res.append(postfix_list[i]*prefix_list[i])



        return res
                

            


