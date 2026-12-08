class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # We will use the information about the cars' position and speed
        # to tell us how much time it will take for the cars to reach the time.
        # Starting with the cars closest to the end, if there is a car before it
        # that would have a lower time, then that means it would catch up and form
        # a fleet.
        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        stack = []

        for p, s in pair:
            stack.append((target - p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)