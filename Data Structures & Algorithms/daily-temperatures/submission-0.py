class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0]*len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                waiting_day = stack.pop()
                answer[waiting_day]= i - waiting_day
            stack.append(i)
        
        return answer



        