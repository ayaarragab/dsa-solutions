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

    def index_transposition(self, value):
        if value == self.memory[0]:
            return 0
        pos = None
        for idx in range(0, self.size):
            if self.memory[idx] == value:
                pos = idx
                break
        if pos is None:
            return -1
        temp = self.memory[pos - 1]
        self.memory[pos - 1] = self.memory[pos]
        self.memory[pos] = temp
        return pos - 1
    
    def __getitem__(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Index out of bounds")
        return self.memory[index]

    def __setitem__(self, index, value):
        if index < 0 or index >= self.size:
            raise IndexError("Index out of bounds")
        self.memory[index] = value

class Array2d:
    def __init__(self, rows, cols, initVal):
        self.matrix = Array(rows)
        for i in range(rows):
            self.matrix[i] = Array(cols)
            for j in range(cols):
                self.matrix[i][j] = initVal

    def __repr__(self):
        return str([ l for l in self.matrix if l is not None])

    def __getitem__(self, index):
        if isinstance(index, tuple) and len(index) == 2:
            row, col = index
            return self.matrix[row][col]
        raise TypeError("Index must be a tuple of two integers")

    def __setitem__(self, index, value):
        if isinstance(index, tuple) and len(index) == 2:
            row, col = index
            self.matrix[row][col] = value

matrix = Array2d(2, 2, 0)
print(matrix[(0, 1)])
matrix[(0, 1)] = 4
print(matrix[(0, 1)])
print(matrix)