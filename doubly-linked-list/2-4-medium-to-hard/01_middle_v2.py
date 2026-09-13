import inspect


class Node:
    def __init__(self, data, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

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

    def debug_print_address(self):
        cur = self.head

        while cur is not None:
            print(f'{cur.data}@{id(cur)}', end='\t->\t')
            cur = cur.next
        print('None')

    def debug_print_node(self, node):
        if node is None:
            print('None')
            return

        prev_value = 'None' if node.prev is None else str(node.prev.data)
        print(prev_value.ljust(5), end='\t')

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
        assert self.head.prev is None
        assert self.tail is not None
        assert self.tail.next is None

        if self.length == 1:
            assert self.head == self.tail
        elif self.length == 2:
            assert self.head.next == self.tail
        else:
            assert self.length == len(self.debug_data)

            # Verify forward pass
            actual_lst_len = 0
            cur = self.head

            while cur is not None:
                cur = cur.next
                actual_lst_len += 1
                assert actual_lst_len < 1000  # Consider infinite cycle

            assert self.length == actual_lst_len

            # Verify backward pass 
            actual_lst_len = 0
            cur = self.tail

            while cur is not None:
                cur = cur.prev
                actual_lst_len += 1
                assert actual_lst_len < 1000  # Consider infinite cycle

            assert self.length == actual_lst_len

    ##############################################
    def print(self):
        cur = self.head

        while cur is not None:
            print(cur.data, end='->')
            cur = cur.next
        print('None')

    def print_reversed(self):
        cur = self.tail

        while cur is not None:
            print(cur.data, end='->')
            cur = cur.prev
        print('None')

    def __iter__(self):
        cur = self.head
        while cur is not None:
            yield cur
            cur = cur.next

    def __repr__(self):
        represent = ''
        cur = self.head

        while cur is not None:
            represent += str(cur.data)
            cur = cur.next
            if cur:
                represent += ', '

        return represent

    ##############################################
    @staticmethod
    def _link(first, second):
        if first:
            first.next = second
        if second:
            second.prev = first

    def insert_end(self, value):
        node = Node(value)
        self._add_node(node)

        if not self.head:
            self.head = self.tail = node
        else:
            self._link(self.tail, node)
            self.tail = node

        self.debug_verify_data_integrity()

    def insert_front(self, value):
        item = Node(value)
        self._add_node(item)

        self._link(item, self.head)
        self.head = item

        if self.length == 1:
            self.tail = self.head

        self.debug_verify_data_integrity()

    def delete_front(self):
        if not self.head:
            return

        next = self.head.next
        self._delete_node(self.head)
        self.head = next

        if self.head:
            self.head.prev = None

        if self.length <= 1:
            self.tail = self.head

        self.debug_verify_data_integrity()

    def delete_last(self):
        if self.length <= 1:
            self.delete_front()
            return

        # previous = self.get_nth(self.length - 1)
        previous = self.tail.prev

        self._delete_node(self.tail)
        self.tail = previous
        self.tail.next = None

        self.debug_verify_data_integrity()

    def _delete_link_node(self, node):
        if not node:
            return
        is_tail = node == self.tail
        prev = node.prev
        self._link(prev, node.next)
        self._delete_node(node)

        if is_tail:
            self.tail = prev

        return prev

    def delete_node_with_key(self, key):
        if not self.length:
            return

        if self.head.data == key:
            self.delete_front()
        else:
            cur = self.head
            while cur:
                if cur.data == key:
                    self._delete_link_node(cur)
                    break
                cur = cur.next

        self.debug_verify_data_integrity()

    def middle_value(self):
        if not self.head:
            return None
        if not self.head.next:
            return self.head
        slow, fast = self.head, self.head

        while fast:
            if fast.next:
                fast = fast.next.next
            else:
                break
            slow = slow.next
        return slow


def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([])
    result = str(lst.middle_value())

    lst.debug_print_existing_nodes()
    expected = 'None'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1])
    result = str(lst.middle_value())

    lst.debug_print_existing_nodes()
    expected = '1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2])
    result = str(lst.middle_value())

    lst.debug_print_existing_nodes()
    expected = '2'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2, 3])
    result = str(lst.middle_value())

    lst.debug_print_existing_nodes()
    expected = '2'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2, 3, 4])
    result = str(lst.middle_value())

    lst.debug_print_existing_nodes()
    expected = '3'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')

def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Odd length 5)')
    
    lst = LinkedList([10, 20, 30, 40, 50])
    result = str(lst.middle_value()) #[cite: 12]

    lst.debug_print_existing_nodes() #[cite: 12]
    expected = '30'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Even length 6)')

    lst = LinkedList([10, 20, 30, 40, 50, 60])
    result = str(lst.middle_value()) #[cite: 12]

    lst.debug_print_existing_nodes() #[cite: 12]
    expected = '40'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test8():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Odd length 7)')

    lst = LinkedList([1, 2, 3, 4, 5, 6, 7])
    result = str(lst.middle_value()) #[cite: 12]

    lst.debug_print_existing_nodes() #[cite: 12]
    expected = '4'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test9():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Even length 8)')

    lst = LinkedList([1, 2, 3, 4, 5, 6, 7, 8])
    result = str(lst.middle_value()) #[cite: 12]

    lst.debug_print_existing_nodes() #[cite: 12]
    expected = '5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test10():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Negative numbers and Zero)')

    lst = LinkedList([-10, -5, 0, 5, 10])
    result = str(lst.middle_value()) #[cite: 12]

    lst.debug_print_existing_nodes() #[cite: 12]
    expected = '0'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test11():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Characters/Strings handling)')

    lst = LinkedList(['a', 'b', 'c', 'd', 'e'])
    result = str(lst.middle_value()) #[cite: 12]

    lst.debug_print_existing_nodes() #[cite: 12]
    expected = 'c'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test12():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Duplicate values)')

    lst = LinkedList([7, 7, 7, 7])
    result = str(lst.middle_value()) #[cite: 12]

    lst.debug_print_existing_nodes() #[cite: 12]
    expected = '7'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test13():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Operation Integrity Check)')

    lst = LinkedList([1, 2, 3])
    _ = str(lst.middle_value()) #[cite: 12]
    
    lst.insert_end(4) #[cite: 12]
    lst.debug_print_existing_nodes() #[cite: 12]
    
    result = str(lst)
    expected = '1, 2, 3, 4'

    assert result == expected, f'Mismatch in list state after operation in {func_name}'
    print('PASSED\n')


def test14():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Stress Test - 100 elements)')

    lst = LinkedList(list(range(1, 101)))
    result = str(lst.middle_value()) #[cite: 12]

    expected = '51'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test15():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Stress Test - 101 elements)')

    lst = LinkedList(list(range(1, 102)))
    result = str(lst.middle_value()) #[cite: 12]

    expected = '51'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


if __name__ == '__main__':
    test1() #[cite: 12]
    test2() #[cite: 12]
    test3() #[cite: 12]
    test4() #[cite: 12]
    test5() #[cite: 12]
    test6()
    test7()
    test8()
    test9()
    test10()
    test11()
    test12()
    test13()
    test14()
    test15()

    print('ALL CASES PASSED')