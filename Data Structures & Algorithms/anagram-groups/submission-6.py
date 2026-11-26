class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=defaultdict(list)
        for s in strs:
            char_count = [0]*26
            for c in s:
                char_count[ord(c)- ord('a')]+=1
            res[tuple(char_count)].append(s)
            
        return list(res.values())
                
#things you could think on your own
#1. two loops yes: dont get stressed you were right. The you realized to initiate the list but you thought it woukd be a hashmap and tried playing around like a hashmap trust yourself bro, thats why you didnt use append lol.
#remember what you are returning, understand why tuples and bro list[x]+=1 you need to remember this syntax by now and for ascii you need to know that its character - 'a'


                

       
        