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

    def _delete_next_node(self, node):
        to_delete = node.next
        assert to_delete is not None

        is_tail = to_delete == self.tail
        # node.next in middle to delete
        node.next = node.next.next
        self._delete_node(to_delete)

        if is_tail:
            self.tail = node

    def delete_even_positions(self): 		# O(?) time - O(?) memory
        ...

def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    lst = LinkedList([10])
    lst.delete_even_positions()
    result = str(lst)
    expected = '10'
    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')

def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    lst = LinkedList([10, 20])
    lst.delete_even_positions()
    result = str(lst)
    expected = '10'
    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')

def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    lst = LinkedList([10, 20, 30])
    lst.delete_even_positions()
    result = str(lst)
    expected = '10, 30'
    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')

def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')
    lst = LinkedList([10, 20, 30, 40])
    lst.delete_even_positions()
    result = str(lst)
    expected = '10, 30'
    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


# --- 20 Additional Test Cases Covering ALL Edge Cases ---
def test_additional_20_cases():
    print("Testing 20 Additional Advanced Cases...")
    
    test_cases = [
        # 1. Empty list
        ([], ''),
        # 2. Length 5 (Odd length)
        ([1, 2, 3, 4, 5], '1, 3, 5'),
        # 3. Length 6 (Even length)
        ([1, 2, 3, 4, 5, 6], '1, 3, 5'),
        # 4. Length 7
        ([10, 20, 30, 40, 50, 60, 70], '10, 30, 50, 70'),
        # 5. Alternating elements
        ([1, 2, 1, 2, 1, 2, 1, 2], '1, 1, 1, 1'),
        # 6. Duplicates with odd length
        ([7, 7, 7, 7, 7], '7, 7, 7'),
        # 7. Duplicates with even length
        ([9, 9, 9, 9], '9, 9'),
        # 8. Large odd length (19 elements)
        (list(range(1, 20)), ', '.join(map(str, range(1, 20, 2)))),
        # 9. Large even length (20 elements)
        (list(range(1, 21)), ', '.join(map(str, range(1, 21, 2)))),
        # 10. Negative numbers
        ([-5, -10, -15, -20], '-5, -15'),
        # 11. Mixed Data Types (Strings & Integers)
        (['head', 2, 'mid', 4, 'tail', 6], 'head, mid, tail'),
        # 12. Single boolean value
        ([True], 'True'),
        # 13. Boolean sequence
        ([True, False, True, False], 'True, True'),
        # 14. Float numbers
        ([1.1, 2.2, 3.3, 4.4], '1.1, 3.3'),
        # 15. Lists as elements
        ([[1], [2], [3], [4]], '[1], [3]'),
        # 16. Tuples as elements
        ([(1, 2), (3, 4), (5, 6)], '(1, 2), (5, 6)'),
        # 17. Decreasing order numbers
        ([100, 90, 80, 70, 60], '100, 80, 60'),
        # 18. Palindrome pattern
        ([1, 2, 3, 2, 1], '1, 3, 1'),
        # 19. All zeros
        ([0, 0, 0, 0, 0, 0], '0, 0, 0'),
        # 20. Two string elements
        (["first", "second"], 'first')
    ]

    for i, (initial_values, expected) in enumerate(test_cases, start=5):
        print(f'Running Case {i}: Input {initial_values[:5]}{"..." if len(initial_values)>5 else ""}')
        
        lst = LinkedList(initial_values)
        lst.delete_even_positions()
        
        # We verify data integrity inherently since it's called inside the class methods
        result = str(lst)
        
        assert result == expected, f'Mismatch in Case {i}:\nExpected = [{expected}]\nResult   = [{result}]'
        print(f'Case {i} PASSED\n')

def test_missing_architectural_cases():
    print("Testing Missing Architectural & Systemic Cases...")
    
    # Case 21: Consecutive Calls
    print("Running Case 21: Consecutive Calls")
    lst1 = LinkedList([1, 2, 3, 4, 5, 6, 7, 8])
    lst1.delete_even_positions() # Should become: 1, 3, 5, 7
    lst1.delete_even_positions() # Should become: 1, 5
    assert str(lst1) == '1, 5'
    assert lst1.tail.data == 5
    print("Case 21 PASSED\n")

    # Case 22: None as actual Data values
    print("Running Case 22: None as Data")
    lst2 = LinkedList([None, 1, None, 2, None, 3])
    lst2.delete_even_positions() # Should keep the Nones at odd positions
    assert str(lst2) == 'None, None, None'
    print("Case 22 PASSED\n")

    # Case 23: Interaction with other methods (Insert -> Delete -> Insert)
    print("Running Case 23: Method Interactions")
    lst3 = LinkedList([1, 2, 3, 4])
    lst3.delete_even_positions() # Becomes: 1, 3
    lst3.insert_end(5)           # Becomes: 1, 3, 5
    lst3.insert_front(0)         # Becomes: 0, 1, 3, 5
    lst3.delete_even_positions() # Becomes: 0, 3
    assert str(lst3) == '0, 3'
    assert lst3.tail.data == 3
    assert lst3.head.data == 0
    print("Case 23 PASSED\n")

    # Case 24: Stress Test (10,000 nodes)
    print("Running Case 24: Stress Test (10,000 elements)")
    lst4 = LinkedList(list(range(1, 10001)))
    lst4.delete_even_positions()
    # Length should be exactly half (5000)
    assert lst4.length == 5000
    # The last element in a 10k list at odd positions is 9999
    assert lst4.tail.data == 9999
    print("Case 24 PASSED\n")

if __name__ == '__main__':
    # Run the original 4 basic tests
    test1()
    test2()
    test3()
    test4()

    # Run the 20 comprehensive edge cases
    test_additional_20_cases()
    test_missing_architectural_cases()
    # Must see to insure no RTE (Run Time Error)
    print('**********************************')
    print('🎉 ALL 24 TEST CASES PASSED 🎉')
    print('**********************************')