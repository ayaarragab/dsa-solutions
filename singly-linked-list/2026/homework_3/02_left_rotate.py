import inspect


class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f'{self.data}'


class LinkedList:
    def __init__(self, initial_values=None):
        self.head = None
        self.tail = None
        self.length = 0

        self.debug_data = []  # add/remove nodes you use

        if initial_values:
            for value in initial_values:
                self.insert_end(value)

    def _add_node(self, node):
        self.debug_data.append(node)
        self.length += 1

    def _delete_node(self, node):
        if node in self.debug_data:
            self.debug_data.remove(node)
        else:
            print("Node does't exist!!")
            return

        self.length -= 1

    def debug_str_address(self):
        temp_head = self.head
        results = []

        while temp_head is not None:
            results.append(f'{temp_head.data}@{id(temp_head)}')
            temp_head = temp_head.next
        return results

    def debug_print_node(self, node):
        if node is None:
            print('None')
            return

        print(str(node.data).ljust(5), end=' -> ')
        next_value = 'None' if node.next is None else str(node.next.data)
        print(next_value.ljust(5), end='\t')

        if node == self.head:
            print("head")
        elif node == self.tail:
            print("tail")
        else:
            print("")

    def debug_print_existing_nodes(self, msg=None):
        if msg:
            print(msg)

        for node in self.debug_data:
            self.debug_print_node(node)

        print('*******************')

        self.debug_verify_data_integrity()

    def debug_verify_data_integrity(self):
        if self.length == 0:
            assert self.head is None
            assert self.tail is None
            return

        assert self.head is not None
        assert self.tail is not None
        assert self.tail.next is None

        if self.length == 1:
            assert self.head == self.tail
        elif self.length == 2:
            assert self.head.next == self.tail
        else:
            actual_lst_len = 0
            temp_head = self.head

            while temp_head is not None:
                temp_head = temp_head.next
                actual_lst_len += 1
                assert actual_lst_len < 1000  # Consider infinite cycle

            assert self.length == actual_lst_len
            assert self.length == len(self.debug_data)

    ##############################################

    def insert_end(self, value):
        node = Node(value)
        self._add_node(node)

        if not self.head:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self.debug_verify_data_integrity()  # ** verify as possible

    def print(self):
        temp_head = self.head

        while temp_head is not None:
            print(temp_head.data, end='->')
            temp_head = temp_head.next
        print('None')

    def __iter__(self):
        temp_head = self.head
        while temp_head is not None:
            yield temp_head
            temp_head = temp_head.next

    def __repr__(self):
        represent = ''
        temp_head = self.head

        while temp_head is not None:
            represent += str(temp_head.data)
            temp_head = temp_head.next
            if temp_head:
                represent += ', '

        return represent

    ##############################################

    def insert_front(self, value):  # O(1) time - O(1) memory
        item = Node(value)
        self._add_node(item)

        item.next = self.head
        self.head = item

        if self.length == 1:
            self.tail = self.head

        self.debug_verify_data_integrity()

    def delete_front(self):                 # O(1) time - O(1) memory
        if not self.head:
            return

        next = self.head.next
        self._delete_node(self.head)
        self.head = next

        if self.length <= 1:
            self.tail = self.head

        self.debug_verify_data_integrity()

    def get_nth(self, n):       # O(n) time - O(1) memory
        temp_head = self.head
        cnt = 1

        while temp_head is not None:
            if cnt == n:
                return temp_head
            temp_head = temp_head.next
            cnt += 1
        return None

    def left_rotate(self, k):
        if self.length <= 1:
            return

        turns = k % self.length

        if turns == 0:
            return

        for _ in range(turns):
            new_head = self.head.next
            self.tail.next = self.head
            self.head.next = None
            self.tail = self.head
            self.head = new_head


def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([])
    lst.left_rotate(1)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = ''

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10])
    lst.left_rotate(1)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20])
    lst.left_rotate(1)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '20, 10'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20])
    lst.left_rotate(2)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10, 20'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20, 30, 40])
    lst.left_rotate(1)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '20, 30, 40, 10'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20, 30, 40])
    lst.left_rotate(2)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '30, 40, 10, 20'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20, 30, 40])
    lst.left_rotate(3)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '40, 10, 20, 30'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')

def test_missing_rotate_cases():
    print("Testing Missing Edge Cases for left_rotate...")

    # --- Case 8: k = 0 (No Rotation) ---
    print("Running Case 8: k = 0")
    lst = LinkedList([10, 20, 30])
    lst.left_rotate(0)
    assert str(lst) == '10, 20, 30'
    print("Case 8 PASSED\n")

    # --- Case 9: k is a multiple of length ---
    print("Running Case 9: k = multiples of length")
    lst = LinkedList([1, 2, 3, 4, 5])
    lst.left_rotate(5)   # length is 5
    assert str(lst) == '1, 2, 3, 4, 5'
    lst.left_rotate(1005) # 1005 % 5 = 0
    assert str(lst) == '1, 2, 3, 4, 5'
    print("Case 9 PASSED\n")

    # --- Case 10: The 2 Billion Test (Massive k) ---
    print("Running Case 10: Massive k (e.g., 2,000,000,003)")
    lst = LinkedList([6, 10, 8, 15])
    # 2000000003 % 4 = 3 (Should act exactly like k=3)
    lst.left_rotate(2000000003) 
    assert str(lst) == '15, 6, 10, 8'
    print("Case 10 PASSED\n")

    # --- Case 11: Negative k (Right Rotation conceptually) ---
    print("Running Case 11: Negative k")
    lst = LinkedList([1, 2, 3, 4])
    # -1 % 4 in Python evaluates to 3. So left_rotate(-1) is left_rotate(3).
    lst.left_rotate(-1) 
    assert str(lst) == '4, 1, 2, 3'
    print("Case 11 PASSED\n")

    # --- Case 12: Operations Post-Rotation ---
    print("Running Case 12: Insertions after rotation")
    lst = LinkedList([10, 20, 30])
    lst.left_rotate(1)    # List becomes: 20, 30, 10
    
    lst.insert_end(40)    # Add to new tail -> 20, 30, 10, 40
    lst.insert_front(100) # Add to new head -> 100, 20, 30, 10, 40
    
    assert str(lst) == '100, 20, 30, 10, 40'
    assert lst.head.data == 100
    assert lst.tail.data == 40
    print("Case 12 PASSED\n")

if __name__ == '__main__':
    test1()
    test2()
    test3()
    test4()
    test5()
    test6()
    test7()
    
    # استدعاء الحالات المفقودة
    test_missing_rotate_cases()