class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_word=""
        #Say we have 2 words: hello and world so first we traverse through the string
        for s in strs:
            #dont forget to typecast
            encoded_word+=str(len(s))+"#"+s
            #we get 2 words
            #print(encoded_word)
            # 5#hello5#world
        return encoded_word


    def decode(self, s: str) -> List[str]:
        decoded_string=[]
        #when there is a start and end kinda problem use 2 pointers i will take the strings, j will check # to get length
        i=0
        j=i+1
        #now that you have the string first you get the length'
        #when you want to control the index use a while loop
        while(i<len(s)):
            while(s[j]!="#"):
                j+=1
            #mistake:length= int(s[j]) #this has 5 now
            #it was caputuring hash instead of the number
            length = int(s[i:j])
            #i=0 j=1
            if (s[j]=="#"):
                decoded_string.append(s[j+1:j+1+length]) #hello and i is on the length ou need to bring it to the end of the word

                #mistake 2: since the word starts at j+1
                #mistake 2 :i=i+length+1
                i=j+length+1
                j=i
                print(i,j, length)
        return decoded_string

            
        
