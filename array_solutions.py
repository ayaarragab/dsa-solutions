import ctypes


class Array:
    def __init__(self, size):
        self.size = size  # user size
        self._capacity = max(16, 2 * size)  # actual memory size

        array_data_type = ctypes.py_object * self._capacity
        self.memory = array_data_type()

        for i in range(self._capacity):
            self.memory[i] = None

    def expand_capacity(self):
        # Double the actual array size
        self._capacity *= 2
        print(f'Expand capacity to {self._capacity}')

        # create a new array of _capacity
        array_data_type = ctypes.py_object * self._capacity
        new_memory = array_data_type()

        for i in range(self.size):  # copy
            new_memory[i] = self.memory[i]

        # use the new memory and delete old one
        del self.memory
        self.memory = new_memory

    def append(self, item):
        if self.size == self._capacity:
            self.expand_capacity()
        self.memory[self.size] = item
        self.size += 1

    def insert(self, idx, item):
        if idx >= self.size:
            self.append(item)
            return
        if idx < -self.size:
            idx = -self.size
        if idx < 0:
            idx += self.size

        if self.size == self._capacity:
            # we can't add any more
            self.expand_capacity()

        # Shift all the data to right first CORRECTLY
        # Shift range (idx, size-1) from the back
        for p in range(self.size - 1, idx - 1, - 1):
            self.memory[p + 1] = self.memory[p]
        self.memory[idx] = item
        self.size += 1

    def right_rotate(self):
        for p in range(self.size - 1, -1, -1):
            print(p, p + 1)
            self.memory[p + 1] = self.memory[p]
        self.memory[0] = self.memory[self.size]
        self.memory[self.size] = None

    def left_rotate(self):
        first_element = self.memory[0]
        for i in range(1, self.size):
            self.memory[i - 1] = self.memory[i]
        self.memory[self.size - 1] = first_element

    def right_rotate_steps(self, times):
        n_turns = times % self.size
        for _ in range(n_turns):
            for idx in range(self.size - 1, -1, -1):
                self.memory[idx + 1] = self.memory[idx]
            self.memory[0] = self.memory[self.size]
            self.memory[self.size] = None
    
    def pop(self, idx):
        if idx < - self.size or idx > self.size - 1:
            raise IndexError('Index out of bounds')
        elif idx < 0 and idx >= - self.size:
            idx = idx + self.size
        elif idx < - self.size:
            idx = - self.size
        element = self.memory[idx]
        if idx == self.size - 1:
            self.memory[idx] = None
            self.size -= 1
            return element
        self.memory[idx] = None
        for i in range(idx, self.size):
            self.memory[i] = self.memory[i + 1]
        self.size -= 1
        return element

    def __repr__(self):
        return str([n for n in self.memory if n is not None])

"""
Testing
"""

def test_pop():
    array = Array(0)
    array.append(10)
    array.append(20)
    array.append(30)
    array.append(40)
    print(array)
    # 10, 20, 30, 40,

    print(array.pop(0))  # 10
    print(array)
    # 20, 30, 40,

    print(array.pop(2))  # 40
    print(array)
    # 20, 30,
    array.append(60)
    array.append(70)
    array.append(80)

    print(array.pop(-1))  # 80
    print(array)
    # 20, 30, 60, 70,

    print(array.pop(-4))  # 20
    print(array)
    # 30, 60, 70,
    # pop index out of range
    array.pop(-4)
    array.pop(3)

test_pop()