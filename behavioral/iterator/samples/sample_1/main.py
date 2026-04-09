class CustomRange:
    def __init__(self, start, stop, step=1) -> None:
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if (
            (self.step > 0 and self.current >= self.stop)
            or
            (self.step < 0 and self.current <= self.stop)
        ):
            raise StopIteration()

        current = self.current
        self.current += self.step
        return current


if __name__ == "__main__":
    for num in CustomRange(10, 100, 5):
        print(num, end=" ")
