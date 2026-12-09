class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()

        #check if it is alphanumeric
        is_alphanum=""
        for c in s:
            if c.isalnum():
                is_alphanum+=c
        

        #initialize pointers l and r
        l=0
        r=len(is_alphanum)-1
        while(l<r):
            if(is_alphanum[l]!=is_alphanum[r]):
                return False
            l+=1
            r-=1

        return True
