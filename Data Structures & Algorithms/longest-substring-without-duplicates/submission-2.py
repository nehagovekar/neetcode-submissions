class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #instead of list make it a set because we want to remove duplicates not_seen = []
        seen=set()
        max_length=0
        left=0
        #right=left+1
        for right in range(len(s)):
            while(s[right] in seen):
                seen.remove(s[left])
                left+=1
            seen.add(s[right])
            max_length=max(max_length, right-left+1)
        return max_length



        