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
            
    def delete_last_occurrence_target(self, target):  # O(n) time - O(1) memory
        if not self.length or (self.length == 1 and self.head.data != target):
            return
        if self.length == 1 and self.head.data == target:
            self._delete_node(self.head)
            self.tail = self.head = None
            return
        prev_to_save = None
        to_be_del = None
        save = None

        prev, curr = None, self.head
        found = False
        while curr:
            if curr.data == target:
                prev_to_save = prev
                to_be_del = curr
                save = curr.next
                found = True
            prev = curr
            curr = curr.next
        if found:
            self._delete_node(to_be_del)
            if to_be_del is self.head:
                new_head = self.head.next
                self.head.next = None
                self.head = new_head
                return
            if to_be_del is self.tail:
                prev_to_save.next = None
                self.tail = prev_to_save
                return
            prev_to_save.next = save
            to_be_del.next = None



def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([])
    lst.delete_last_occurrence_target(10)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = ''

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10])
    lst.delete_last_occurrence_target(10)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = ''

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20])
    lst.delete_last_occurrence_target(10)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '20'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20])
    lst.delete_last_occurrence_target(10)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '20'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20, 20, 40, 20, 50])
    lst.delete_last_occurrence_target(20)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10, 20, 20, 40, 50'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20, 30, 40, 50, 40])
    lst.delete_last_occurrence_target(40)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10, 20, 30, 40, 50'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20, 30, 40, 50, 40])
    lst.delete_last_occurrence_target(50)

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10, 20, 30, 40, 40'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test_missing_last_occurrence_cases():
    print("Testing Missing Edge Cases for delete_last_occurrence_target...")

    # --- Case 8: Target is NOT in the list ---
    # التأكد من أن الكود لا يحذف أي شيء ولا يتعطل إذا كان العنصر غير موجود
    print("Running Case 8: Target not found")
    lst = LinkedList([10, 20, 30])
    lst.delete_last_occurrence_target(40)
    assert str(lst) == '10, 20, 30'
    print("Case 8 PASSED\n")

    # --- Case 9: Target is exactly at the Tail ---
    # من أهم الحالات للتأكد من تحديث self.tail بشكل صحيح
    print("Running Case 9: Target at the Tail")
    lst = LinkedList([10, 20, 30])
    lst.delete_last_occurrence_target(30)
    assert str(lst) == '10, 20'
    assert lst.tail.data == 20  # التأكد أن الذيل تم تحديثه
    print("Case 9 PASSED\n")

    # --- Case 10: All elements are identical ---
    # المفروض يحذف آخر عنصر فقط (الذيل)
    print("Running Case 10: All elements identical")
    lst = LinkedList([10, 10, 10, 10])
    lst.delete_last_occurrence_target(10)
    assert str(lst) == '10, 10, 10'
    assert lst.tail.data == 10
    print("Case 10 PASSED\n")

    # --- Case 11: Consecutive targets at the tail ---
    # التأكد من التفرقة بين الظهور الأخير وما قبله مباشرة في نهاية القائمة
    print("Running Case 11: Consecutive targets at the tail")
    lst = LinkedList([10, 20, 20])
    lst.delete_last_occurrence_target(20)
    assert str(lst) == '10, 20'
    assert lst.tail.data == 20
    print("Case 11 PASSED\n")

    # --- Case 12: Multiple data types ---
    # التأكد من أن المقارنة تعمل بشكل سليم مع النصوص
    print("Running Case 12: Strings / Mixed data types")
    lst = LinkedList(['apple', 'banana', 'apple', 'cherry'])
    lst.delete_last_occurrence_target('apple')
    assert str(lst) == 'apple, banana, cherry'
    print("Case 12 PASSED\n")

    # --- Case 13: Operations Post-Deletion (Tail verification) ---
    # إضافة عنصر بعد حذف الذيل لضمان عدم وجود روابط تالفة
    print("Running Case 13: Insertion after tail deletion")
    lst = LinkedList([1, 2, 3])
    lst.delete_last_occurrence_target(3) # List becomes [1, 2]
    lst.insert_end(4)                    # List should become [1, 2, 4]
    
    assert str(lst) == '1, 2, 4'
    assert lst.tail.data == 4
    print("Case 13 PASSED\n")

if __name__ == '__main__':
    test1()
    test2()
    test3()
    test5()
    test6()
    test7()
    
    test_missing_last_occurrence_cases()