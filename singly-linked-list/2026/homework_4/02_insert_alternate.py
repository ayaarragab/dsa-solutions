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

    def insert_alternate(self, another_lst):  # O(n) time - O(1) memory
        if not self.length and not another_lst.length:
            return

        lst2_len = another_lst.length

        if not self.length and lst2_len:
            self.head = another_lst.head
            if lst2_len == 1:
                self.tail = self.head
                self._add_node(self.head)
                return
            self.add_to_debug_list(self.head)
            self.tail = another_lst.tail
            return

        if self.length and not lst2_len:
            return


        curr1, curr2 = self.head, another_lst.head

        while curr1.next and curr2.next:
            save1 = curr1.next
            save2 = curr2.next
            curr1.next = curr2
            curr2.next = save1
            self._add_node(curr2)
            curr1 = save1
            curr2 = save2

        if not curr1.next and not curr2.next:
            curr1.next = curr2
            self.tail = another_lst.tail
            self._add_node(curr2)
            return
        if not curr2.next and curr1.next:
            save = curr1.next
            curr1.next = curr2
            curr2.next = save
            self._add_node(curr2)
            return
        if not curr1.next and curr2.next:
            curr1.next = curr2
            self.add_to_debug_list(curr2)
            self.tail = another_lst.tail
            return
        

    def add_to_debug_list(self, node):
        temp = node
        while temp:
            self._add_node(temp)
            temp = temp.next

def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([])
    lst2 = LinkedList([])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = ''

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([10])
    lst2 = LinkedList([])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '10'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([])
    lst2 = LinkedList([10])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '10'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')



def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([1])
    lst2 = LinkedList([2])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 2'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([1, 2])
    lst2 = LinkedList([3])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 3, 2'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([1])
    lst2 = LinkedList([2, 3])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 2, 3'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([1, 2, 3])
    lst2 = LinkedList([4, 5, 6])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 4, 2, 5, 3, 6'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test8():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([1, 2, 3])
    lst2 = LinkedList([])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 2, 3'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test9():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([])
    lst2 = LinkedList([1, 2, 3])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 2, 3'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test10():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst1 = LinkedList([1, 2, 3])
    lst2 = LinkedList([4, 5, 6, 7, 8])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 4, 2, 5, 3, 6, 7, 8'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')

def test11():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (lst1 is significantly longer)')

    lst1 = LinkedList([1, 2, 3, 4, 5, 6])
    lst2 = LinkedList([7, 8])
    lst1.insert_alternate(lst2)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 7, 2, 8, 3, 4, 5, 6'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test12():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Operation Integrity - lst1 longer)')

    lst1 = LinkedList([1, 2, 3])
    lst2 = LinkedList([4])
    lst1.insert_alternate(lst2)
    
    # التأكد من صحة الـ tail بإضافة عنصر جديد
    lst1.insert_end(5)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 4, 2, 3, 5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test13():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Operation Integrity - lst2 longer)')

    lst1 = LinkedList([1])
    lst2 = LinkedList([2, 3, 4])
    lst1.insert_alternate(lst2)
    
    # التأكد من صحة الـ tail الجديد اللي جي من lst2
    lst1.insert_end(5)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 2, 3, 4, 5'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test14():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Post-Operation Integrity - equal lengths)')

    lst1 = LinkedList([1, 2])
    lst2 = LinkedList([3, 4])
    lst1.insert_alternate(lst2)
    
    # التأكد من التحديث السليم للـ tail عند التساوي
    lst1.insert_end(5)

    lst1.debug_print_existing_nodes()
    result = str(lst1)
    expected = '1, 3, 2, 4, 5'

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

