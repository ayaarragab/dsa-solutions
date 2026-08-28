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

    def _get_prev(self, node):
        curr = self.head
        while curr.next != node:
            curr = curr.next
        return curr

    def swap_head_tail(self):  # O(?) time - O(?) memory
        if self.length <= 1:
            return

        if self.length == 2:
            self.tail.next = self.head
            self.head.next = None
            self.head, self.tail = self.tail, self.head
            return

        after_head, before_tail = self.head.next, self._get_prev(self.tail)

        before_tail.next = self.head
        self.head.next = None
        self.tail.next = after_head
        self.head, self.tail = self.tail, self.head
        self.debug_verify_data_integrity()



def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([])
    lst.swap_head_tail()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = ''

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10])
    lst.swap_head_tail()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20])
    lst.swap_head_tail()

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

    lst = LinkedList([10, 20, 30])
    lst.swap_head_tail()

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '30, 20, 10'

    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20, 30, 40])
    before = lst.debug_str_address()

    lst.swap_head_tail()

    after = lst.debug_str_address()
    after[0], after[-1] = after[-1], after[0]
    assert before == after, 'Swap addresses NOT values'

    lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '40, 20, 30, 10'



    assert result == expected, \
        f'Mismatch between expected=[{expected}] ' \
        f'and result=[{result}] in {func_name}'
    print('PASSED\n')



def test_missing_swap_cases():
    print("Testing Missing Edge Cases for swap_head_tail...")

    # --- Case 6: Consecutive Swaps (Double Swap) ---
    # التبديل مرتين متتاليتين يجب أن يعيد القائمة لحالتها الأصلية تماماً
    print("Running Case 6: Consecutive Swaps")
    lst = LinkedList([1, 2, 3, 4, 5])
    lst.swap_head_tail() # -> 5, 2, 3, 4, 1
    lst.swap_head_tail() # -> 1, 2, 3, 4, 5
    assert str(lst) == '1, 2, 3, 4, 5'
    assert lst.head.data == 1
    assert lst.tail.data == 5
    print("Case 6 PASSED\n")

    # --- Case 7: Same Values at Head and Tail ---
    # إذا كان الرأس والذيل يحملان نفس القيمة، يجب التأكد أن التبديل تم بالعناوين (Addresses) وليس مجرد القيم
    print("Running Case 7: Duplicates at extremities")
    lst = LinkedList([7, 2, 3, 7])
    before = lst.debug_str_address()
    lst.swap_head_tail()
    after = lst.debug_str_address()
    after[0], after[-1] = after[-1], after[0]
    
    assert before == after, 'Addresses should swap even if values are identical'
    assert str(lst) == '7, 2, 3, 7'
    print("Case 7 PASSED\n")

    # --- Case 8: Interactions (Insertions after Swap) ---
    # التأكد من أن التبديل لم يفسد روابط الـ head والـ tail عند إضافة عناصر جديدة لاحقاً
    print("Running Case 8: Operations post-swap")
    lst = LinkedList([10, 20, 30])
    lst.swap_head_tail() # -> 30, 20, 10
    
    lst.insert_end(40)   # -> 30, 20, 10, 40
    assert lst.tail.data == 40
    
    lst.insert_front(0)  # -> 0, 30, 20, 10, 40
    assert lst.head.data == 0
    
    assert str(lst) == '0, 30, 20, 10, 40'
    print("Case 8 PASSED\n")

    # --- Case 9: Long List (Stress Test within Limits) ---
    # اختبار قائمة طويلة مع الالتزام بشرط assert actual_lst_len < 1000 
    print("Running Case 9: Long List (900 elements)")
    lst = LinkedList(list(range(1, 901))) 
    lst.swap_head_tail()
    
    result = str(lst).split(', ')
    assert result[0] == '900'  # الـ Head الجديد
    assert result[-1] == '1'   # الـ Tail الجديد
    assert result[1] == '2'    # العنصر الثاني لم يتأثر
    assert result[-2] == '899' # العنصر قبل الأخير لم يتأثر
    
    assert lst.head.data == 900
    assert lst.tail.data == 1
    print("Case 9 PASSED\n")
# --- Case 10: Deletion after Swap ---
    print("Running Case 10: Deletion after Swap")
    lst = LinkedList([10, 20, 30, 40])
    lst.swap_head_tail() # أصبحت: 40, 20, 30, 10
    
    lst.delete_front()   # المفروض تحذف الـ 40 وتخلي الـ 20 هي الـ head
    assert str(lst) == '20, 30, 10'
    assert lst.head.data == 20
    assert lst.tail.data == 10
    print("Case 10 PASSED\n")

    # --- Case 11: Traversal via get_nth after Swap ---
    print("Running Case 11: Traversal and get_nth")
    lst = LinkedList(['First', 'Middle', 'Last'])
    lst.swap_head_tail() # أصبحت: 'Last', 'Middle', 'First'
    
    # التأكد من ترتيب العناصر الجديد باستخدام الدالة
    assert lst.get_nth(1).data == 'Last'   # الرأس الجديد
    assert lst.get_nth(2).data == 'Middle' # العنصر الأوسط كما هو
    assert lst.get_nth(3).data == 'First'  # الذيل الجديد
    assert lst.get_nth(4) is None          # خارج حدود القائمة
    print("Case 11 PASSED\n")

    # --- Case 12: Mixed Data Types ---
    print("Running Case 12: Mixed and Complex Data Types")
    lst = LinkedList([None, True, [1, 2, 3], "End"])
    lst.swap_head_tail() 
    
    expected = 'End, True, [1, 2, 3], None'
    assert str(lst) == expected
    assert lst.head.data == "End"
    assert lst.tail.data is None
    print("Case 12 PASSED\n")

if __name__ == '__main__':
    test1()
    test2()
    test3()
    test4()
    test5()
    
    test_missing_swap_cases()

