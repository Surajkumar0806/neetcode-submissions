class Solution:
    def trap(self, height: List[int]) -> int:
        water = 0
        left_max = 0
        right_max = height[-1]
        left_max_array = []
        right_max_array = []
        for num in height:
            left_max = max(left_max, num)
            left_max_array.append(left_max)
        for num in height[::-1]:
            right_max = max(right_max, num)
            right_max_array.append(right_max)
        right_max_array.reverse()
        for i in range(len(height)):
            water += min(left_max_array[i], right_max_array[i]) - height[i]
        return water 