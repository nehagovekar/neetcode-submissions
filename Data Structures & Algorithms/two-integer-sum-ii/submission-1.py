class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        l=0
        r=len(numbers)-1

        while(l<r):
            current_sum= numbers[l] + numbers[r]
            if(current_sum==target):
                return [l+1,r+1]
            if(current_sum>target):
                r-=1
            else:
                l+=1
           

        return []
#doubts
#why return nums[l]-1 and not nums[l] similarly for nums[r] --> miss they wanted indices not values - Two Sum (LeetCode 1): Return indices (0-indexed).
#- Two Sum II (LeetCode 167): Return indices (1-indexed).
#- Neither asks you to return the actual numbers.
#mistake: see if the current sum is greater than target we need smaller noso we decrease r.

        