class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        # 1,1,1,1,1 5 
        l,r = 0, len(people)-1
        count=0
        while l<r:
            if people[l]+people[r]>limit:
                r-=1
                count+=1
            else:
                l+=1
                r-=1
                count+=1
        if l==r and r>=0:
            count+=1
        return count 