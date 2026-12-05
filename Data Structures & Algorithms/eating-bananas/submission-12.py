class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = max(piles)
        result = high
        while low <= high:
            mid = (low + high)//2
            total_hours = 0
            for pile in piles:
                total_hours += (pile + mid - 1) // mid
            if total_hours <= h:
                result = mid
                high = mid - 1
            else:
                low = mid + 1 #increases the speed 
        return result 

# here low, high and middle are not about index they are about the values 
# pile / k is something like distance / speed where pile is the current distance need to be covered at the rate of k which gives how much time does it take 
# here is how it works low is set to be the lowest number of banana eaten that is 1 and the highest number of banana can be eaten that is max(piles) and mid is the value btw the lowest and the highest. first considering this mid value as the speed will find some much time does it take to eat every pile that is (pile + mid - 1)//mid and time taken for each pile is added and total time is compared to h value if total is smaller than h then it is saved and then high=mid-1 is done to check if there is speed slower than this. if total > h then in that case speed is increased by increasing the lower low = mid + 1 