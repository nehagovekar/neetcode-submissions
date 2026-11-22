class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        There are 3 steps to this problem:
        1.Create a hashmap with k-v pair where key: number and value is the frequency of the number
        2. {1:3,2:2,3:1}
        Now, use bucket sort where the index of the list will be the frequency and the numbers of those frequencies will be the value for that index
        3. For loop in reverse for getting the top k
        '''

        freqDict ={}
        for n in range(len(nums)):
            freqDict[nums[n]] = freqDict.get(nums[n],0)+1
#{1: 3, 2: 2, 3: 1}
        sortedList = defaultdict(list)

        for i, v in freqDict.items():
            sortedList[v].append(i)
# {1: [1], 2: [2], 3: [3]})
        res=[]
        for i in range(len(nums),0, -1):
            for num in sortedList[i]:
                res.append(num)
                if(len(res)==k):
                    return res
#mistake/confusion: Outer loop = which bucket should I check?
#Inner loop = which numbers are inside this bucket?
#we are iterating list of list hence to get numbers, 2 loops




        
        