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

    def _embed_after(self, node, value):
        # Add a node with value between node and its next
        new_node = Node(value)
        self._add_node(new_node)
        new_node.next = node.next
        node.next = new_node

    def insert_sorted(self, value): 		# O(n) time - O(1) memory
        new_node = Node(value)

        if self.length == 0:
            self.head = new_node
            self.tail = new_node
            self._add_node(new_node)
            return

        self._add_node(new_node)

        inserted = False
        prev, curr = None, self.head
        while curr:
            if value <= curr.data:
                if prev:
                    prev.next = new_node
                    new_node.next = curr
                else:
                    new_node.next = curr
                    self.head = new_node
                inserted = True
                break
            prev = curr
            curr = curr.next

        if not inserted:
            self.tail.next = new_node
            self.tail = new_node

        if self.tail.next:
            self.tail = self.tail.next


def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([])
    lst.insert_sorted(77)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '77'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10])
    lst.insert_sorted(77)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10, 77'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([100])
    lst.insert_sorted(77)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '77, 100'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20, 30, 40])
    lst.insert_sorted(77)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10, 20, 30, 40, 77'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([100, 200, 300, 400])
    lst.insert_sorted(100)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '100, 100, 200, 300, 400'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([100, 200, 300, 400])
    lst.insert_sorted(150)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '100, 150, 200, 300, 400'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([100, 200, 300, 400])
    lst.insert_sorted(250)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '100, 200, 250, 300, 400'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')



def test8():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([100, 200, 300, 400])
    lst.insert_sorted(350)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '100, 200, 300, 350, 400'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')
def test_comprehensive_insert_sorted():
    print("Testing 32 Comprehensive Cases for insert_sorted...")

    test_cases = [
        # --- 1. Base & Single Element ---
        ([], 5, '5'),
        ([10], 5, '5, 10'),
        ([10], 15, '10, 15'),
        ([10], 10, '10, 10'),

        # --- 2. Two Elements ---
        ([10, 20], 5, '5, 10, 20'),
        ([10, 20], 15, '10, 15, 20'),
        ([10, 20], 25, '10, 20, 25'),
        ([10, 20], 10, '10, 10, 20'),
        ([10, 20], 20, '10, 20, 20'),

        # --- 3. Duplicates & Boundaries ---
        ([10, 20, 30], 10, '10, 10, 20, 30'),
        ([10, 20, 30], 30, '10, 20, 30, 30'),
        ([10, 10, 10], 10, '10, 10, 10, 10'),
        ([10, 10, 20, 20], 15, '10, 10, 15, 20, 20'),
        ([10, 20, 20, 30], 20, '10, 20, 20, 20, 30'),
        ([10, 20, 30, 30, 40], 30, '10, 20, 30, 30, 30, 40'),

        # --- 4. Negative Numbers ---
        ([-10, -5, 0, 5], -7, '-10, -7, -5, 0, 5'),
        ([-20, -10], -30, '-30, -20, -10'),
        ([-20, -10], -5, '-20, -10, -5'),
        ([-5, 0, 5], 0, '-5, 0, 0, 5'),

        # --- 5. Floats / Decimals ---
        ([1.1, 2.2, 3.3], 2.5, '1.1, 2.2, 2.5, 3.3'),
        ([1.1, 2.2, 3.3], 0.5, '0.5, 1.1, 2.2, 3.3'),
        ([1.1, 2.2], 4.4, '1.1, 2.2, 4.4'),
        ([1.0, 2.0], 1.5, '1.0, 1.5, 2.0'),

        # --- 6. Strings (Lexicographical order) ---
        (['apple', 'cherry'], 'banana', 'apple, banana, cherry'),
        (['a', 'c'], 'a', 'a, a, c'),
        (['a', 'b'], 'z', 'a, b, z'),
        (['apple', 'banana'], 'apple', 'apple, apple, banana'),

        # --- 7. Booleans (False=0, True=1) ---
        ([False, True], False, 'False, False, True'),
        ([False, False], True, 'False, False, True'),

        # --- 8. Long Lists & Large Gaps ---
        ([10, 1000], 50, '10, 50, 1000'),
        (list(range(10, 100, 10)), 45, '10, 20, 30, 40, 45, 50, 60, 70, 80, 90'),
        (list(range(10, 100, 10)), 5, '5, 10, 20, 30, 40, 50, 60, 70, 80, 90'),
        (list(range(10, 100, 10)), 105, '10, 20, 30, 40, 50, 60, 70, 80, 90, 105')
    ]

    for i, (initial_values, val_to_insert, expected) in enumerate(test_cases, start=9):
        print(f'Running Case {i}: Insert {val_to_insert} into {initial_values[:3]}{"..." if len(initial_values)>3 else ""}')
        
        lst = LinkedList(initial_values)
        lst.insert_sorted(val_to_insert)
        
        result = str(lst)
        assert result == expected, f'Mismatch in Case {i}:\nExpected = [{expected}]\nResult   = [{result}]'
        print(f'Case {i} PASSED\n')


def test_insertion_sort_simulation():
    # بناءً على الكومنت في الكود بتاعك إن الفكرة دي بتستخدم في الـ Insertion Sort
    print("Running Case 42: Insertion Sort Simulation")
    
    unsorted_data = [50, 20, 60, 10, 30, 40, 20, 5]
    lst = LinkedList([])
    
    # هنضيف عناصر غير مرتبة في قائمة فارغة، المفروض الدالة ترتبهم تلقائياً
    for val in unsorted_data:
        lst.insert_sorted(val)
        
    expected = '5, 10, 20, 20, 30, 40, 50, 60'
    assert str(lst) == expected
    print("Case 42 PASSED (List sorted successfully)\n")


if __name__ == '__main__':
    # 1. Run your original tests
    test1()
    test2()
    test3()
    test4()
    test5()
    test6()
    test7()
    test8()

    # 2. Run the 32 comprehensive tests
    test_comprehensive_insert_sorted()
    
    # 3. Run the sort simulation test
    test_insertion_sort_simulation()

    print('**********************************')
    print('🎉 ALL TEST CASES PASSED 🎉')
    print('**********************************')