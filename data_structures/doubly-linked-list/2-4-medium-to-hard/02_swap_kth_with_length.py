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

    def get_nth_left(self, curh, n):  # O(n) time - O(1) memory
        cnt = 1

        while curh is not None:
            if cnt == n:
                return curh
            curh = curh.next
            cnt += 1
        return None

    def get_nth_right(self, curh, n):  # O(n) time - O(1) memory
        cnt = 1

        while curh is not None:
            if cnt == n:
                return curh
            curh = curh.prev
            cnt += 1
        return None

    def swap_nodes(self, one, two):
        prev_one = one.prev
        prev_two = two.prev

        next_one = one.next
        next_two = two.next


        if one.next == two:
            one.next = next_two
            two.prev = prev_one
            one.prev = two
            two.next = one
            if next_two:
                next_two.prev = one
            if prev_one:
                prev_one.next = two
            return
        else:
            one.next = next_two
            two.prev = prev_one
            one.prev = prev_two
            two.next = next_one

        if prev_one:
            prev_one.next = two
        if prev_two:
            prev_two.next = one

        if next_one:
            next_one.prev = two
        if next_two:
            next_two.prev = one

    # First think in the different scenarios, then handle them
    def swap_kth(self, k):
        if (self.length < 2) or (k > self.length) or (k < 1) or ((self.length % 2 != 0) and (k == (self.length // 2) + 1)):
            return

        org_head = self.head
        org_tail = self.tail

        self.insert_end(0)
        self.insert_front(0)

        one = self.get_nth_left(org_head, k)
        two = self.get_nth_right(org_tail, k)

        if k <= (self.length - 2) // 2:
            self.swap_nodes(one, two)
        else:
            self.swap_nodes(two, one)

        self.delete_front()
        self.delete_last()


def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2, 3, 4, 5])
    lst.swap_kth(1)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '5, 2, 3, 4, 1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2, 3, 4, 5])
    lst.swap_kth(2)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 4, 3, 2, 5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2, 3, 4, 5, 6])
    lst.swap_kth(3)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 2, 4, 3, 5, 6'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2, 3, 4, 5, 6])
    lst.swap_kth(5)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 5, 3, 4, 2, 6'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1])
    lst.swap_kth(1)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2])
    lst.swap_kth(1)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '2, 1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Empty List, k=1)')

    lst = LinkedList([])
    lst.swap_kth(1)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = ''

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test8():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 2, k=2 - Reversed)')

    lst = LinkedList([1, 2])
    lst.swap_kth(2)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '2, 1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test9():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 3, k=1 - Head and Tail)')

    lst = LinkedList([1, 2, 3])
    lst.swap_kth(1)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '3, 2, 1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test10():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 3, k=2 - Middle, same node)')

    lst = LinkedList([1, 2, 3])
    lst.swap_kth(2)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 2, 3'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test11():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 3, k=3 - Tail and Head)')

    lst = LinkedList([1, 2, 3])
    lst.swap_kth(3)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '3, 2, 1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test12():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 4, k=1 - Head and Tail)')

    lst = LinkedList([1, 2, 3, 4])
    lst.swap_kth(1)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '4, 2, 3, 1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test13():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 4, k=2 - Adjacent nodes left-right)')

    lst = LinkedList([1, 2, 3, 4])
    lst.swap_kth(2)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 3, 2, 4'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test14():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 4, k=3 - Adjacent nodes right-left)')

    lst = LinkedList([1, 2, 3, 4])
    lst.swap_kth(3)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 3, 2, 4'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test15():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 4, k=4 - Tail and Head)')

    lst = LinkedList([1, 2, 3, 4])
    lst.swap_kth(4)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '4, 2, 3, 1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test16():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 5, k=3 - Exact Middle)')

    lst = LinkedList([1, 2, 3, 4, 5])
    lst.swap_kth(3)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 2, 3, 4, 5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test17():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 5, k=4 - Inverse of k=2)')

    lst = LinkedList([1, 2, 3, 4, 5])
    lst.swap_kth(4)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 4, 3, 2, 5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test18():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 5, k=5 - Inverse of k=1)')

    lst = LinkedList([1, 2, 3, 4, 5])
    lst.swap_kth(5)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '5, 2, 3, 4, 1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test19():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 6, k=1 - Head and Tail)')

    lst = LinkedList([1, 2, 3, 4, 5, 6])
    lst.swap_kth(1)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '6, 2, 3, 4, 5, 1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test20():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 6, k=2)')

    lst = LinkedList([1, 2, 3, 4, 5, 6])
    lst.swap_kth(2)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 5, 3, 4, 2, 6'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test21():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 6, k=4 - Adjacent right-left)')

    lst = LinkedList([1, 2, 3, 4, 5, 6])
    lst.swap_kth(4)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 2, 4, 3, 5, 6'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test22():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 6, k=6 - Tail and Head)')

    lst = LinkedList([1, 2, 3, 4, 5, 6])
    lst.swap_kth(6)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '6, 2, 3, 4, 5, 1'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test23():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Length 7, k=4 - Middle node)')

    lst = LinkedList([1, 2, 3, 4, 5, 6, 7])
    lst.swap_kth(4)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 2, 3, 4, 5, 6, 7'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test24():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Out of bounds k > length)')

    lst = LinkedList([1, 2, 3])
    lst.swap_kth(4)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 2, 3'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test25():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Extreme out of bounds k >> length)')

    lst = LinkedList([1, 2, 3])
    lst.swap_kth(100)
    result = str(lst)

    lst.debug_print_existing_nodes()
    expected = '1, 2, 3'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test26():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Op Integrity: Insert after Head/Tail swap)')

    lst = LinkedList([1, 2, 3])
    lst.swap_kth(1)
    
    lst.insert_end(4)
    lst.insert_front(0)
    
    result = str(lst)
    lst.debug_print_existing_nodes()
    expected = '0, 3, 2, 1, 4'

    assert result == expected, f'Mismatch in list state after operation in {func_name}'
    print('PASSED\n')


def test27():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Op Integrity: Insert after Adjacent swap)')

    lst = LinkedList([1, 2, 3, 4])
    lst.swap_kth(2)
    
    lst.insert_end(5)
    
    result = str(lst)
    lst.debug_print_existing_nodes()
    expected = '1, 3, 2, 4, 5'

    assert result == expected, f'Mismatch in list state after operation in {func_name}'
    print('PASSED\n')


def test28():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Op Integrity: Deletions after middle swap)')

    lst = LinkedList([1, 2, 3])
    lst.swap_kth(2)
    
    lst.delete_front()
    lst.delete_last()
    
    result = str(lst)
    lst.debug_print_existing_nodes()
    expected = '2'

    assert result == expected, f'Mismatch in list state after operation in {func_name}'
    print('PASSED\n')


if __name__ == '__main__':
    # test1()
    # test2()
    # test3()
    # test4()
    # test5()
    # test6()
    # test7()
    test8()
    test9()
    test10()
    test11()
    test12()
    test13()
    test14()
    test15()
    test16()
    test17()
    test18()
    test19()
    test20()
    test21()
    test22()
    test23()
    test24()
    test25()
    test26()
    test27()
    test28()

    print('ALL CASES PASSED')