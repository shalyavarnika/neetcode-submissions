class MinStack:

    def __init__(self):
        self.stack = deque()

    def push(self, val: int) -> None:
        if len(self.stack) == 0:
            self.stack.appendleft((val, val))
        else:
            self.stack.appendleft((val, min(val, self.stack[0][1])))

    def pop(self) -> None:
        self.stack.popleft()

    def top(self) -> int:
        return self.stack[0][0]

    def getMin(self) -> int:
        return self.stack[0][1]