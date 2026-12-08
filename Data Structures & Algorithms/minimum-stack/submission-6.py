class MinStack:
    # We will use two stacks, one to act as the regular
    # stack, and the other to keep track of the minimum
    # at each interaction with the stack.

    def __init__(self):
        self.stack, self.minStack = [], []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minStack:
            self.minStack.append(val)
        else:
            self.minStack.append(min(self.minStack[-1], val))

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
