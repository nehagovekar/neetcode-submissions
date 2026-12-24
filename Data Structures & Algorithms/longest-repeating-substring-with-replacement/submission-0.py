class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''Sliding window problem with the window length being variable"
        '''
        #  We should have the count of each character in the string to know which character is most likely to be repeated in that window
        count = {}
        res=0

        #sliding window, one pointer still and one pointer to traverse the entire string
        l=0
        for r in range(len(s)):
            #the syntax to count the frequency always lol is the step 1
            count[s[r]]= count.get(s[r],0) + 1

            #checking the logic of valid window length
            #you need ummmm a condition such that a. window length minus the max characters repeated in the dict should not exceed k because we can only replace those characters
            while (r-l+1) - max(count.values()) > k:
                #then the window becomes invalid so we move the left pointer but before that wr need to decrement the count by 1
                 count[s[l]] -=1
                 l+=1



            #after step 1, the next obvious thing we know is that we want the max of the max and the window length so lets write that here
            res=max(res, r-l+1)

            #before that we should check if the window legnth is valid or not so lesgooo up again

        return res


'''things to remember
1.sliding window two pointers mostly one moving the loop, while loop to check if condition is valid or window is valid, getting the max most of the times, moving left pointer when window invalid
2. remember the syntax of decreasing a count --> count[s[l]]-=1
'''
        