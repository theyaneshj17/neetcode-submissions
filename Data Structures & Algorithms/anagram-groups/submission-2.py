class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        result =[]

        hashmap ={}

        for word in strs:

            sorted_word =''.join(sorted(word))

            if sorted_word not in hashmap:

                hashmap[sorted_word]=[]

            hashmap[sorted_word].append(word)

        for key, value in hashmap.items():

            result.append(value)




        return result


        