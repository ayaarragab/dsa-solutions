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
    
    def delete_last(self):
        if self.length <= 1:
            self.delete_front()
            return

        # Tail is at length-1
        previous = self.get_nth(self.length - 1)

        self._delete_node(self.tail)
        self.tail = previous
        self.tail.next = None

        self.debug_verify_data_integrity()

    def _delete_next_node(self, node):
        to_delete = node.next
        assert to_delete is not None

        is_tail = to_delete == self.tail
        # node.next in middle to delete
        node.next = node.next.next
        self._delete_node(to_delete)

        if is_tail:
            self.tail = node
    def delete_nodes_from_start_to_end(self, node1, node2):
        curr = node1
        while curr != node2:
            self._delete_node(curr)
            curr = curr.next
    
    def delete_all_repeated_from_sorted(self):  # O(n^2) time - O(1) memory
        if self.length <= 1:
            return
        curr = self.head
        while curr:
            data = curr.data
            temp = curr
            while temp and temp.data == data:
                temp = temp.next
            if curr.next != temp:
                if curr == self.head and temp and temp == self.tail:
                    self.delete_nodes_from_start_to_end(curr, temp)
                    self.head = self.tail = temp
                    break
                if curr == self.head and not temp:
                    self.delete_nodes_from_start_to_end(curr, None)
                    self.head = self.tail = None
                    break
                if curr != self.head and not temp:
                    self.delete_nodes_from_start_to_end(curr, None)
                    curr2 = self.head
                    while curr2.next != curr:
                        curr2 = curr2.next
                    self.tail = curr2
                    curr2.next = None
                    break
                if curr != self.head and temp:
                    self.delete_nodes_from_start_to_end(curr, temp)
                    curr2 = self.head
                    while curr2.next != curr:
                        curr2 = curr2.next
                    curr2.next = temp
                    curr = temp
                    continue
                if curr == self.head and temp and temp != self.tail:
                    self.delete_nodes_from_start_to_end(curr, temp)
                    self.head = temp
                    curr = temp
                    continue
            curr = curr.next



def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = ''

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 1])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = ''

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 1, 1])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = ''

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 1, 2, 2])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = ''

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 1, 2, 3, 3, 4, 4, 5, 6])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '2, 5, 6'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 1, 2, 3, 3, 4, 4, 5, 6, 7, 7])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '2, 5, 6'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test8():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2, 2, 2, 2, 3, 3, 3, 3])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '1'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test9():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2, 3, 4])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '1, 2, 3, 4'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')



def test10():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Two distinct elements)')

    lst = LinkedList([10, 20])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10, 20'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test11():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Duplicates exactly at the end)')

    lst = LinkedList([1, 2, 2])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '1'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test12():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Duplicates exactly at the beginning)')

    lst = LinkedList([1, 1, 2])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '2'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test13():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Negative numbers and Zeros)')

    lst = LinkedList([-5, -5, -1, -1, 0, 0, 2, 2, 3])
    lst.delete_all_repeated_from_sorted()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '3'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test14():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Operation Integrity - Tail Check after end duplicates)')

    lst = LinkedList([1, 2, 3, 3])
    lst.delete_all_repeated_from_sorted()
    
    lst.insert_end(4)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '1, 2, 4'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test15():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Operation Integrity - After all deleted)')

    lst = LinkedList([7, 7, 7])
    lst.delete_all_repeated_from_sorted()
    
    lst.insert_end(8)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '8'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


if __name__ == '__main__':
    test1()
    test2()
    test3()
    test4()
    test5()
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