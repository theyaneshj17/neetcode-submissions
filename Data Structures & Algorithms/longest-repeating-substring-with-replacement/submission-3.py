class Solution:
    def characterReplacement(self, s: str, k: int) -> int:


        i=0
        j=0
        n= len(s)

        hashmap={}

        answer =0

        maxfreq =0


        while j < n:


            hashmap[s[j]] = 1+ hashmap.get(s[j], 0)

            maxfreq  = max(maxfreq, hashmap[s[j]])


            window_size =j-i+1

            if window_size - maxfreq > k:

                hashmap[s[i]]-=1

                i+=1

            answer = max(answer, j-i+1)





            j+=1

        return answer


        