class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #since this one is an unsorted array, we will say l and r are next to each other and we keep trying to find bigger product or maybe not :p
        l=0
        r=len(heights)-1
        max_water=0
        while(l<r):
            h= min(heights[l],heights[r])
            w=r-l
            product=h*w #6
            #Then, we move the pointer that has the smaller height value. Can you think why we only move the pointer at smaller height?
            if(heights[l]>heights[r]):
                r-=1
            elif(heights[l]<heights[r]):
                l+=1
            else:
                l+=1
                r-=1
            #product=(h*w)
            max_water= max(product, max_water) 

        return max_water
            

        #the entire point being understanding which pointer to move, in this case it is the pointer with greater height which has greater chance of giving us the maximum product :D