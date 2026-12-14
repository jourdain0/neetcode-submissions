class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Sort the cars by their position, from closest to the target to farthest.
        # Calculate each of their time to get to the target, and use a stack to
        # know if that car will catch up to the car/fleet in front of them (they
        # would have a lower time)
        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        stack = []

        for p, s in pair:
            stack.append((target - p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        
        return len(stack)