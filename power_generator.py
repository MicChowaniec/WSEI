class PowerGenerator:
    def __init__(self, a, n):
        self.a = a
        self.n = n
        self.current_index = 1
        self.current_value = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current_index > self.n:
            raise StopIteration

        self.current_value *= self.a
        self.current_index += 1
        return self.current_value

gen = PowerGenerator(a=2, n=5)

for value in gen:
    print(value)