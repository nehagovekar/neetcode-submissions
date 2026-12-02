class Solution:

    def encode(self, strs: List[str]) -> str:
        #to encode a string first get the length then add a hash then add the string 
        encoded_string=""
        for s in strs:
            #dont forget to typecast
            encoded_string+=(str(len(s))+"#"+s)
          #  print(encoded_string)
            #5#Hello5#World
        
        return encoded_string


    def decode(self, s: str) -> List[str]:
        i=0
        j=i+1
        res=[]

        while(i<len(s)):
            #i is 5, j is #
            #mistake 1:if(j!="#"):
            #know when to use if and when to use while
            while(s[j]!="#"):
                j+=1
            leng = int(s[i:j])
            print(leng)
            res.append(s[j+1:j+(leng)+1])
            i=j+leng + 1
            j=i
        return res

        
        #mistake one on the next day: s[j] understand traversing an index and a character
        #mistake 2: typecast -_-

