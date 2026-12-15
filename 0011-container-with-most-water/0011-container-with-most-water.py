class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        # left=0
        # right=len(height)-1
        # max_water=0
        # while left<right:

        #     width=right-left
        #     h=min(height[left] , height[right])
        #     water=h*width

        #     if water > max_water:
        #         max_water=water

        #     if height[left]<height[right]:
        #         left+=1
        #     else:
        #         right-=1
        # return max_water
        left = 0
        right = len(height)-1
        max_water = 0
        while left<right:
            h = min(height[left],height[right])
            w = right - left
            water = h*w

            if water>max_water:
                max_water = water
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return max_water