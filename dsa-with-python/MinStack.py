class MinStack:
    def __init__(self):
        self._min = 10_000
        self._stack = []

    def push(self, val: int) -> None:
        top_tuple = (val, self._calculatemin(val))
        self._stack.append(top_tuple)

    def pop(self) -> None:
        if self._stack:
            (val, min) = self._stack.pop()
            self._min = self._stack[-1][
                1
            ]  # Setting the _min to min value that is in Top
            return val
        return "Stack is empty"

    def top(self) -> int:
        if self._stack:
            (val, min) = self._stack[-1]
            return val
        return "Stack is empty"

    def get_min(self) -> int:
        if self._stack:
            (val, min) = self._stack[-1]
            return min
        return "Stack is empty"

    def _calculatemin(self, val: int) -> int:
        self._min = min(self._min, val)
        return self._min
