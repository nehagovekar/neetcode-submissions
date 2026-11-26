class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #Whenever it is most frequent elements use bucket sort :D its log(n)
        #1. We will traverse nums and have ahashmap with k:v k is number and v is freq
        #2. Now, the frequency (value) will be the index of a list and we append the k to it as the value on that index
        #3. traverse loop in reverse until res len !=k

        cnt={}
        res=[]
        for n in nums:
            cnt[n]=cnt.get(n,0)+1
            #print(cnt)
        
#remember this syntax freq = [[] for _ in range(len(nums) + 1)]
        freq=[[] for _ in range(len(nums)+1)]
        for num, count in cnt.items():
            freq[count].append(num)
           # print(freq)
        
        #mistake you did: for i in range(1,len(nums), -1):
        for i in range(len(freq)-1,0,-1):
            for num in freq[i]:
                res.append(num) 
                if len(res)==k:
                    return res


#pros: you remembered the logic correctly, you learnt from previous mistake when to use hashmap and when to use list. But, you struggle to understanf why it is important to initialize buckets before traversing and applying bucket sort. You understood we need two loops but you forgot how to use the inner loop  its simple since its a list simple for num in freq[i] works!
             



        