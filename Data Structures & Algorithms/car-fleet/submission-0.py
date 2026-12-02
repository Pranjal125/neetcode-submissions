class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet = []

        for pos, sp in sorted(zip(position, speed), reverse=True):
            time = (target - pos)/sp
            if not fleet or time > fleet[-1]:
                fleet.append(time)
            else :
                continue
        return len(fleet)
                

        