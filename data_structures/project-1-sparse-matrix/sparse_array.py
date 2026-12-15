import inspect

class Node:
    def __init__(self, index, value, prev=None, next=None):
        self.index = index
        self.value = value
        self.prev = prev
        self.next = next


class SparseArray:
    def __init__(self, length):
        self.head = None
        self.tail = None
        self.length = length

    def __str__(self):
        curr = self.head
        string = ''
        while curr:
            string = (string + ', ' if string else '') + str(curr.value) + '@' + str(curr.index)
            curr = curr.next
        return string

    def add_node_to_list(self, index, value):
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
            self.add_node_to_list(index, value)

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

array = SparseArray(11)

array.set_value(2, 5)
array.set_value(2, 10)
array.set_value(9, 100)

print(array)
array.print_as_array()


def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    array = SparseArray(15)
    array.set_value(5, 50)  # idx, value
    array.set_value(2, 20)
    array.set_value(8, 80)
    array.set_value(4, 4000)
    array.set_value(4, 40)

    result = str(array)
    expected = '20@2, 40@4, 50@5, 80@8'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    array = SparseArray(15)
    array.set_value(5, 'Mostafa')  # idx, value
    array.set_value(2, 20)

    result = str(array)
    expected = '20@2, Mostafa@5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    array = SparseArray(15)
    array.set_value(5, 50)
    array.set_value(2, 20)
    array.set_value(8, 80)
    array.set_value(4, 4000)
    array.set_value(4, 40)

    array2 = SparseArray(15)
    array2.set_value(5, 3)
    array2.set_value(14, 100)

    array.add(array2)

    result = str(array)
    expected = '20@2, 40@4, 53@5, 80@8, 100@14'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    array = SparseArray(15)

    array2 = SparseArray(15)
    array2.set_value(5, 3)
    array2.set_value(14, 100)

    array.add(array2)

    result = str(array)
    expected = '3@5, 100@14'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    array = SparseArray(15)
    array.set_value(5, 3)
    array.set_value(14, 100)

    array2 = SparseArray(15)


    array.add(array2)

    result = str(array)
    expected = '3@5, 100@14'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test6():
    # Be careful with customer requirements. Why not add strings? or any addable object?

    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    array = SparseArray(15)
    array.set_value(0, 'Most')
    array.set_value(2, 'Ibrahim')

    array2 = SparseArray(15)
    array2.set_value(0, 'afa')
    array2.set_value(1, 'Saad')


    array.add(array2)

    result = str(array)
    expected = 'Mostafa@0, Saad@1, Ibrahim@2'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def driver():
    array = SparseArray(15)
    array.set_value(5, 50)  # idx, value
    array.set_value(2, 20)
    array.set_value(8, 80)
    array.set_value(4, 4000)
    array.set_value(4, 40)

    print(array.get_value(8), array.get_value(9))
    # 80 None

    print(array)
    # 20@2, 40@4, 50@5, 80@8

    array.print_as_array()
    # 0 0 20 0 40 50 0 0 80 0 0 0 0 0 0

    array2 = SparseArray(15)
    array2.set_value(5, 3)
    array2.set_value(14, 100)

    print(array2)
    # 3@5, 100@14
    array.add(array2)
    print(array)
    # 20@2, 40@4, 53@5, 80@8, 100@14


if __name__ == '__main__':
    test1()
    test2()
    test3()
    test4()
    test5()
    test6()

    # Must see to insure no RTE
    print('ALL CASES PASSED')

