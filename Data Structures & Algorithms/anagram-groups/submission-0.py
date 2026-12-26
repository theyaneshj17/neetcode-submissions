class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count={}
        for stro in strs:
            ss =''.join(sorted(stro))

            if ss not in count:
                count[ss]=[]
            count[ss].append(stro)
            
        return list(count.values())



        