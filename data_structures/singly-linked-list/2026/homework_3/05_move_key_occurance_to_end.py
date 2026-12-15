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

    def _move_to_end(self, cur, prv):
        # Move cur after the tail and return its next
        next = cur.next
        self.tail.next = cur

        if prv:
            prv.next = next
        else:
            self.head = next  # cur was self.head

        self.tail = cur
        self.tail.next = None
        return next

    def move_key_occurance_to_end(self, target):  # O(n) time - O(1) memory
        if self.length <= 1:
            return
        if self.length <= 2:
            if self.head.data == target:
                temp = self.head
                self.tail.next = self.head
                self.head.next = None
                self.head = self.tail
                self.tail = temp
                return
        fixed_tail = self.tail
        prev, curr = None, self.head
        while curr != fixed_tail:
            if curr.data == target:
                if curr == self.head:
                    new_head = self.head.next
                    self.tail.next = self.head
                    self.head.next = None
                    self.tail = self.head
                    self.head = new_head
                    curr = self.head
                elif curr != self.tail:
                    prev.next = curr.next
                    self.tail.next = curr
                    curr.next = None
                    self.tail = curr
                    curr = prev.next
            else:
                prev = curr
                curr = curr.next



def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([])
    lst.move_key_occurance_to_end(10)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = ''

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10])
    lst.move_key_occurance_to_end(10)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20])
    lst.move_key_occurance_to_end(10)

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

    lst = LinkedList([1, 2, 3, 2, 4, 1])
    lst.move_key_occurance_to_end(1)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '2, 3, 2, 4, 1, 1'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([5, 2, 3, 2, 1, 1])
    lst.move_key_occurance_to_end(1)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '5, 2, 3, 2, 1, 1'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 1, 1, 1])
    lst.move_key_occurance_to_end(1)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '1, 1, 1, 1'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([1, 2, 3, 1, 2, 4, 1, 7, 1, 8, 1, 1])
    lst.move_key_occurance_to_end(1)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '2, 3, 2, 4, 7, 8, 1, 1, 1, 1, 1, 1'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test_missing_move_to_end_cases():
    print("Testing Missing Edge Cases for move_key_occurance_to_end...")

    # --- Case 8: Target is NOT in the list ---
    print("Running Case 8: Target not found")
    lst = LinkedList([10, 20, 30])
    lst.move_key_occurance_to_end(40)
    assert str(lst) == '10, 20, 30'
    print("Case 8 PASSED\n")

    # --- Case 9: Consecutive targets at the head ---
    print("Running Case 9: Consecutive targets at the head")
    lst = LinkedList([1, 1, 1, 2, 3])
    lst.move_key_occurance_to_end(1)
    # المفروض أن يتم نقل كل الوحدات إلى النهاية بالترتيب
    assert str(lst) == '2, 3, 1, 1, 1'
    assert lst.head.data == 2
    assert lst.tail.data == 1
    print("Case 9 PASSED\n")

    # --- Case 10: Target in the exact middle ---
    print("Running Case 10: Target in the exact middle")
    lst = LinkedList([10, 20, 10, 30, 40])
    lst.move_key_occurance_to_end(10)
    assert str(lst) == '20, 30, 40, 10, 10'
    print("Case 10 PASSED\n")

    # --- Case 11: Operations Post-Move (Tail verification) ---
    print("Running Case 11: Insertions after moving to end")
    lst = LinkedList([1, 2, 3])
    lst.move_key_occurance_to_end(1)  # أصبحت: 2, 3, 1
    
    # نضيف عنصر جديد للتأكد أن self.tail سليم ومربوط بنهاية القائمة
    lst.insert_end(4)                 # يجب أن تصبح: 2, 3, 1, 4
    
    assert str(lst) == '2, 3, 1, 4'
    assert lst.tail.data == 4
    print("Case 11 PASSED\n")

if __name__ == '__main__':
    test1()
    test2()
    test3()
    test4()
    test5()
    test6()
    test7()
    
    test_missing_move_to_end_cases()