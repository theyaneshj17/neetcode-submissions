class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        

        i=0

        j=0

        n=len(s)

        hashmap={}

        count =0

        while j< n:



            while s[j] in hashmap:


                if s[i] in hashmap:

                    hashmap[s[i]]=hashmap[s[i]]-1


                    if hashmap[s[i]]==0:

                        del hashmap[s[i]]
                    

                i+=1


            hashmap[s[j]] = 1+hashmap.get(s[j], 0)

            count = max(count, j-i+1)

           









            j+=1

        return count
