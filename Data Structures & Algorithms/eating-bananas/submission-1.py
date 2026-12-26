class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        minspeed =1
        maxspeed = max(piles)

        l= minspeed
        r =maxspeed
        res =0

        while l <=r:

            m = (l +r) //2

            totalhours =0
            for pile in piles:

                totalhours += math.ceil(float(pile) / m);

            if totalhours <=h:

                res = m

                r= m-1
                
            else:
                
                l = m + 1

        return res


        