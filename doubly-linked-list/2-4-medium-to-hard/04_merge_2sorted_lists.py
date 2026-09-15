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

        #previous = self.get_nth(self.length - 1)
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

    def merge_2sorted_list(self, other):  # On+m
        if not other.head:
            return
        if other.head and not self.head:
            self.debug_data.extend(other.debug_data)
            self.head = other.head
            self.tail = other.tail
            self.length += other.length
            return
        head2, tail2 = other.head, other.tail

        if head2.data > self.tail.data:
            self.debug_data.extend(other.debug_data)
            self.tail.next = head2
            head2.prev = self.tail
            self.tail = tail2
            self.length += other.length
            return
        if head2.data < self.head.data and tail2.data < self.tail.data:
            self.debug_data.extend(other.debug_data)
            tail2.next = self.head
            self.head.prev = tail2
            self.head = head2
            self.length += other.length
            return

        def insert_before(curr2, curr1):
            before_curr1 = curr1.prev
            if before_curr1:
                before_curr1.next = curr2
            else:
                self.head = curr2
            curr2.prev = before_curr1
            curr2.next = curr1
            curr1.prev = curr2
    
        curr1, curr2 = self.head, head2

        while curr1 and curr2:
            while curr2 and curr1.data >= curr2.data:
                save = curr2.next
                insert_before(curr2, curr1)
                self._add_node(curr2)
                curr2 = save
            if curr1 == self.tail and curr2 and curr1.data < curr2.data:
                self._add_node(curr2)
                curr1.next = curr2
                curr2.prev = curr1
                if curr2 == tail2:
                    self.tail = curr2
                break
            curr1 = curr1.next

def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([10, 20, 30, 40, 50])
    lst2 = LinkedList([15, 17, 22, 24, 35])

    lst1.merge_2sorted_list(lst2)
    lst1.debug_print_existing_nodes()

    result = str(lst1)
    expected = '10, 15, 17, 20, 22, 24, 30, 35, 40, 50'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([10, 20, 30, 40, 50])
    lst2 = LinkedList([5, 17, 22, 24, 60])

    lst1.merge_2sorted_list(lst2)
    lst1.debug_print_existing_nodes()

    result = str(lst1)
    expected = '5, 10, 17, 20, 22, 24, 30, 40, 50, 60'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([10, 20, 30, 40, 50])
    lst2 = LinkedList([60])

    lst1.merge_2sorted_list(lst2)
    lst1.debug_print_existing_nodes()

    result = str(lst1)
    expected = '10, 20, 30, 40, 50, 60'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([60])
    lst2 = LinkedList([10, 20, 30, 40, 50])

    lst1.merge_2sorted_list(lst2)
    lst1.debug_print_existing_nodes()

    result = str(lst1)
    expected = '10, 20, 30, 40, 50, 60'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([])
    lst2 = LinkedList([10, 20, 30, 40, 50])

    lst1.merge_2sorted_list(lst2)
    lst1.debug_print_existing_nodes()

    result = str(lst1)
    expected = '10, 20, 30, 40, 50'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([10, 20, 30, 40, 50])
    lst2 = LinkedList([])

    lst1.merge_2sorted_list(lst2)
    lst1.debug_print_existing_nodes()

    result = str(lst1)
    expected = '10, 20, 30, 40, 50'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')

def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Both lists are empty)')

    lst1 = LinkedList([])
    lst2 = LinkedList([])

    lst1.merge_2sorted_list(lst2) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = ''

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test8():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (lst1 completely smaller than lst2 - No interleaving)')

    lst1 = LinkedList([1, 2, 3])
    lst2 = LinkedList([4, 5, 6])

    lst1.merge_2sorted_list(lst2) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '1, 2, 3, 4, 5, 6'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test9():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (lst1 completely larger than lst2 - No interleaving)')

    lst1 = LinkedList([4, 5, 6])
    lst2 = LinkedList([1, 2, 3])

    lst1.merge_2sorted_list(lst2) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '1, 2, 3, 4, 5, 6'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test10():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (All elements are duplicates across both lists)')

    lst1 = LinkedList([2, 2, 2])
    lst2 = LinkedList([2, 2])

    lst1.merge_2sorted_list(lst2) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '2, 2, 2, 2, 2'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test11():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Some duplicates and interleaving)')

    lst1 = LinkedList([1, 3, 3, 5])
    lst2 = LinkedList([2, 3, 4, 5])

    lst1.merge_2sorted_list(lst2) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '1, 2, 3, 3, 3, 4, 5, 5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test12():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Negative numbers and zeros)')

    lst1 = LinkedList([-10, 0, 5])
    lst2 = LinkedList([-5, 0, 10])

    lst1.merge_2sorted_list(lst2) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '-10, -5, 0, 0, 5, 10'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test13():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Single element lists - lst1 < lst2)')

    lst1 = LinkedList([1])
    lst2 = LinkedList([2])

    lst1.merge_2sorted_list(lst2) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '1, 2'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test14():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Single element lists - lst1 > lst2)')

    lst1 = LinkedList([2])
    lst2 = LinkedList([1])

    lst1.merge_2sorted_list(lst2) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '1, 2'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test15():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Single element lists - lst1 == lst2)')

    lst1 = LinkedList([5])
    lst2 = LinkedList([5])

    lst1.merge_2sorted_list(lst2) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '5, 5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test16():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Operation Integrity - Insert End)')

    lst1 = LinkedList([1, 3])
    lst2 = LinkedList([2, 4])
    lst1.merge_2sorted_list(lst2) #[cite: 12]
    
    # This will fail if self.tail or self.tail.next is corrupted
    lst1.insert_end(5) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '1, 2, 3, 4, 5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test17():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Operation Integrity - Insert Front)')

    lst1 = LinkedList([2, 3])
    lst2 = LinkedList([4, 5])
    lst1.merge_2sorted_list(lst2) #[cite: 12]
    
    # This will fail if self.head or self.head.prev is corrupted
    lst1.insert_front(1) #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '1, 2, 3, 4, 5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test18():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Operation Integrity - Delete Front)')

    lst1 = LinkedList([1, 2])
    lst2 = LinkedList([3, 4])
    lst1.merge_2sorted_list(lst2) #[cite: 12]
    
    lst1.delete_front() #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '2, 3, 4'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test19():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Operation Integrity - Delete Last)')

    lst1 = LinkedList([1, 2])
    lst2 = LinkedList([3, 4])
    lst1.merge_2sorted_list(lst2) #[cite: 12]
    
    lst1.delete_last() #[cite: 12]
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '1, 2, 3'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test20():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Merge with list of completely different length scale)')

    lst1 = LinkedList([1, 100])
    lst2 = LinkedList([2, 3, 4, 5, 6, 7, 8, 9, 10])
    lst1.merge_2sorted_list(lst2) #[cite: 12]
    
    lst1.debug_print_existing_nodes() #[cite: 12]

    result = str(lst1)
    expected = '1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 100'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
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
    test16()
    test17()
    test18()
    test19()
    test20()
    # Must see to insure no RTE
    print('ALL CASES PASSED')

