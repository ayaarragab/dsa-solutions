import inspect
class Node:
    def __init__(self, index, value, prev=None, next=None):
        self.index = index
        self.value = value
        self.prev = prev
        self.next = next

class SparseArray:
    def __init__(self, length, index=0):
        self.head = None
        self.tail = None
        self.length = length
        self.index = index
  
    def __str__(self):
        curr = self.head
        string = ''
        while curr:
            string = (string + ', ' if string else '') + str(curr.value) + '@' + str(curr.index)
            curr = curr.next
        return string

    def add_node_to_list_(self, index, value):
        new_node = Node(index, value)

        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.add_node_sorted(new_node)

    def add_node_sorted(self, node):
        curr = self.head
        while curr and curr.index < node.index:
            curr = curr.next
        self.add_before_node(node, curr)

    def add_node_to_end(self, node):
        self.tail.next = node
        node.prev = self.tail
        node.next = None
        self.tail = node

    def add_before_node(self, new_node, after_node):
        if not after_node:
            self.add_node_to_end(new_node)
        else:
            before = after_node.prev
            if before:
                before.next = new_node
            else:
                self.head = new_node
            new_node.prev = before
            new_node.next = after_node
            after_node.prev = new_node

    def get_value(self, index):
        curr = self.head
        while curr and curr.index != index:
            curr = curr.next

        return None if not curr else curr

    def set_value(self, index, value):
        if index >= self.length:
            print("Out of index")
            return
        nodeExist = self.get_value(index)
        if nodeExist:
            nodeExist.value = value
        else:
            if value == 0:
                return
            self.add_node_to_list_(index, value)

    def print_as_array(self):
        cnt = 0
        curr = self.head
        while cnt < self.length:
            if curr and curr.index == cnt:
                print(curr.value, end="  ")
                curr = curr.next
            else:
                print(0, end="  ")
            cnt += 1
        print()

    def is_index_exist(self, index):
        curr = self.head
        while curr:
            if curr.index == index:
                return curr
            curr = curr.next
        return False

    def add(self, arr2):
        if self.length != arr2.length:
            return
        curr2 = arr2.head
        while curr2:
            curr_exists = self.is_index_exist(curr2.index)
            if curr_exists:
                result = curr_exists.value + curr2.value
                if not result:
                    return
                curr_exists.value = result
            else:
                self.set_value(curr2.index, curr2.value)
            curr2 = curr2.next
                

class SparseMatrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.array = SparseArray(rows)

    def __str__(self):
        string = ''
        cnt = 0
        curr_list = self.array.head
        while curr_list:
            curr = curr_list.value.head
            string_p1 = string + f"Row ${curr_list.index}: "
            string_p2 = ''
            while curr:
                string_p2 = (string_p2 + ', ' if string_p2 else '') + str(curr.index) + '@' + str(curr.value)
                curr = curr.next
            string = string_p1 + string_p2
            string = string + "\n"
            curr_list = curr_list.next
            cnt += 1
        return string

    def get_list_(self, index):
        curr = self.array.head
        while curr and curr.index != index:
            curr = curr.next
        return None if not curr else curr.value

    def is_valid_pair(self, row, col):
        if row >= self.rows or col >= self.cols:
            print("Out of index")
            return


    def set_value(self, row, col, value):
        list_Exists = self.get_list_(row)
        if list_Exists:
            self.set_value_in_existing_list(row, col, value, list_Exists)
        else:
            self.set_value_in_new_list(row, col, value)

    def set_value_in_new_list(self, row, col, value):
        self.is_valid_pair(row, col)
        list_ = SparseArray(self.cols, row)
        list_.set_value(col, value)
        self.insert_to_sorted_matrix(list_, row)

    def set_value_in_existing_list(self, row, col, value, list):
        self.is_valid_pair(row, col)
        list.set_value(col, value)

    def insert_to_sorted_matrix(self, list_, rowNum):
        curr = self.array.head
        while curr and curr.index < rowNum:
            curr = curr.next
        
        save_before = None
        save_next = None
        
        if curr:
            save_before = curr.prev
            save_next = curr
        else:
            save_before = self.array.tail
        
        new_node = Node(rowNum, list_, save_before, save_next)
        
        if save_before:
            save_before.next = new_node
        else:
            self.array.head = new_node
            self.array.tail = new_node
        if save_next:
            save_next.prev = new_node
        else:
            self.array.tail = new_node

    def get_value(self, row, col):
        list_ = self.get_list_(row)
        if not list_:
            return None
        node = list_.get_value(col)
        if not node:
            return None
        return node.value

    def print_zeros(self):
        string = ''
        for i in range(self.cols):
            if i == self.cols - 1:
                string += "0"
                break
            string += "0  "
        print(string)
        

    def print_as_2darray(self):
        cnt = 0
        curr_list = self.array.head
        while cnt < self.rows:
            if curr_list and curr_list.index == cnt:
                curr_list.value.print_as_array()
                curr_list = curr_list.next
            else:
                self.print_zeros()
            cnt += 1
        print()


    def copy_matrix(self, matrix2):
        self.array.head = matrix2.array.head
        self.array.tail = matrix2.array.tail

    def copy_list(self, l2):
        curr_node = l2.value.head
        while curr_node:
            self.set_value(l2.value.index, curr_node.index, curr_node.value)
            curr_node = curr_node.next

    def is_index_exist(self, index):
        curr = self.array.head
        while curr:
            if curr.index == index:
                return curr
            curr = curr.next
        return False

    def validate_two_lists(self, matrix2):
        if self.rows != matrix2.rows or self.cols != matrix2.cols or not matrix2.array.head:
            return

    def add(self, matrix2):
        self.validate_two_lists(matrix2)
        c2_list = matrix2.array.head
        if not self.array.head:
            self.copy_matrix(matrix2)
            return
        while c2_list:
            is_list_exists = self.is_index_exist(c2_list.value.index)
            if is_list_exists:
                is_list_exists.value.add(c2_list.value)
            else:
                self.copy_list(c2_list)
            c2_list = c2_list.next


def test16_add():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(6, 6)
    
    matrix.set_value(5, 1, 1)
    matrix.set_value(3, 1, 1)
    matrix2 = SparseMatrix(6, 6)
    matrix2.set_value(2, 0, 1)
    matrix2.set_value(1, 1, 1)
    matrix.add(matrix2)
    print(matrix)
    matrix.print_as_2darray()

def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(10, 10)
    matrix.set_value(1, 1, 1)
    matrix.set_value(2, 2, 2)
    matrix.set_value(5, 5, 5)
    print(matrix)
    matrix.print_as_2darray()

def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(10, 10)
    print(matrix)
    matrix.print_as_2darray()

def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(10, 10)
    matrix.set_value(1, 1, 1)
    matrix.set_value(2, 2, 2)
    matrix.set_value(5, 5, 5)
    matrix.set_value(5, 5, 10)
    value = matrix.get_value(2, 2)
    print(value)
    print(matrix)
    matrix.print_as_2darray()

def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(10, 10)
    matrix.set_value(1, 1, 1)
    matrix.set_value(1, 1, 100)
    matrix.set_value(1, 4, 50)
    matrix.set_value(1, 8, 50)
    matrix.set_value(1, 11, 50)

    matrix.set_value(5, 5, 10)
    print(matrix)
    matrix.print_as_2darray()


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(10, 10)
    matrix.set_value(1, 1, 1)
    matrix.set_value(1, 1, 100)
    matrix.set_value(1, 4, 50)
    matrix.set_value(1, 8, 50)
    matrix.set_value(1, 11, 50)
    print(matrix)
    matrix.print_as_2darray()

def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(2, 2)
    matrix.set_value(1, 1, 1)
    matrix.set_value(1, 1, 100)
    matrix.set_value(1, 4, 50)
    matrix.set_value(1, 8, 50)
    matrix.set_value(1, 11, 50)
    print(matrix)
    matrix.print_as_2darray()

def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(6, 6)
    matrix.set_value(1, 0, -1)
    matrix.set_value(1, 1, 1)
    matrix.set_value(1, 2, 100)
    matrix.set_value(1, 3, 50)
    matrix.set_value(1, 4, 50)
    print(matrix)
    matrix.print_as_2darray()

def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(1, 1)
    matrix.set_value(0, 0, -1)
    matrix.set_value(1, 1, 1)
    matrix.set_value(1, 2, 100)
    matrix.set_value(1, 3, 50)
    matrix.set_value(1, 4, 50)
    print(matrix)
    matrix.print_as_2darray()

def test8():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(1, 1)
    matrix.set_value(1, 1, 1)
    matrix.set_value(1, 2, 100)
    matrix.set_value(1, 3, 50)
    matrix.set_value(1, 4, 50)
    print(matrix)
    matrix.print_as_2darray()

def test9():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(10, 10)
    matrix.set_value(6, 5, 1)
    matrix.set_value(6, 4, 100)
    matrix.set_value(1, 8, 50)
    matrix.set_value(1, 4, 50)
    print(matrix)
    matrix.print_as_2darray()

def test9():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(10, 10)
    matrix.set_value(9, 9, 50)
    matrix.set_value(0, 0, 1)
    matrix.set_value(0, 9, 50)
    print(matrix)
    matrix.print_as_2darray()

def test10_add():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(10, 10)
    matrix.set_value(9, 9, 50)
    matrix.set_value(0, 0, 1)
    matrix.set_value(0, 9, 50)
    matrix2 = SparseMatrix(10, 10)
    matrix2.set_value(9, 9, 1)
    matrix2.set_value(0, 0, 1)
    matrix2.set_value(0, 9, 1)
    matrix.add(matrix2)
    print(matrix)
    matrix.print_as_2darray()


def test11_add():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(2, 2)
    
    matrix.set_value(0, 0, 1)
    matrix.set_value(1, 1, 1)
    matrix2 = SparseMatrix(2, 2)
    matrix2.set_value(0, 0, 1)
    matrix2.set_value(1, 1, 1)
    matrix.add(matrix2)
    print(matrix)
    matrix.print_as_2darray()

def test12_add():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(2, 2)
    
    matrix.set_value(0, 0, 1)
    matrix.set_value(1, 1, 1)
    matrix2 = SparseMatrix(2, 2)
    matrix.add(matrix2)
    print(matrix)
    matrix.print_as_2darray()

def test13_add():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(2, 2)
    
    matrix.set_value(0, 0, 1)
    matrix.set_value(1, 1, 1)
    matrix2 = SparseMatrix(2, 2)
    matrix2.add(matrix)
    print(matrix2)
    matrix2.print_as_2darray()

def test14_add():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix = SparseMatrix(5, 5)

    matrix.set_value(4, 4, 1)
    matrix.set_value(0, 0, 1)
    matrix.set_value(1, 1, 1)
    matrix2 = SparseMatrix(5, 5)
    matrix2.add(matrix)
    print(matrix2)
    matrix2.print_as_2darray()

def test15_add():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    matrix1 = SparseMatrix(5, 5)
    matrix2 = SparseMatrix(5, 5)
    matrix1.add(matrix2)
    print(matrix1)
    matrix1.print_as_2darray()



if __name__ == "__main__":
    # test1()
    # test2()
    # test3()
    # test4()
    # test5()
    # test6()
    # test7()
    # test8()
    # test9()
    test10_add()
    test11_add()
    test12_add()
    test13_add()
    test14_add()
    test15_add()
    test16_add()