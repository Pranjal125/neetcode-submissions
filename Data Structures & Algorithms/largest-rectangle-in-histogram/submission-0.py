class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        
        for i, h in enumerate(heights):           
            start = i
            while stack and h < stack[-1][1]:     
                prev_start, prev_height = stack.pop()
                width = i - prev_start
                max_area = max(max_area, prev_height * width)
                start = prev_start       
            stack.append((start, h))
        
        for start, height in stack:
            width = len(heights) - start
            max_area = max(max_area, height * width)
        
        return max_area