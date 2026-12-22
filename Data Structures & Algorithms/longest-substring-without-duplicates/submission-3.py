class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #okay lets start with what we know, since we dont know the length of the window but we know we need two pointers this is a sliding window problem 

        #just like duplicate number question we will have a set to check if the character is already present
        seen=set()
        l=0
        max_length= 0

        for r in range(len(s)):
            #here we want to traverse in a way that if we find the character in seen we remove the left most one and add the right most, that way we see the max lengthOfLongestSubstring
            while(s[r] in seen):
                seen.remove(s[l])
                l+=1
            seen.add(s[r])
            max_length=max(max_length, r-l+1)

        return max_length
            
'''
mistakes I made:
1.Please don't keep repeating the same mistake, understand when to use an if condition and when to use a while condition
2.r-l+1 :)
'''


        