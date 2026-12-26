class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import Counter

        s1map = Counter(s1)
        s2map = {}

        l = 0
        for r in range(len(s2)):
            char = s2[r]
            s2map[char] = 1 + s2map.get(char, 0)

            # Shrink the window if it becomes larger than s1
            while r - l + 1 > len(s1):
                s2map[s2[l]] -= 1
                if s2map[s2[l]] == 0:
                    del s2map[s2[l]]
                l += 1

            # Check if maps match
            if s1map == s2map:
                return True

        return False
