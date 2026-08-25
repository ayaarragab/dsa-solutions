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

    def reverse(self):  # O(?) time - O?) memory
        if self.length <= 1:
            return
        prev, curr = None, self.head
        save_old_tail = None
        while curr:
            save_it = curr.next
            curr.next = prev
            if not prev:
                save_old_tail = self.tail
                self.tail = curr
                
            prev = curr
            curr = save_it
            if curr == save_old_tail:
                self.head = curr


def test1():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([])
    lst.reverse()

    #lst.debug_print_existing_nodes()
    result = str(lst)
    expected = ''

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test2():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10])
    lst.reverse()

    #lst.debug_print_existing_nodes()
    result = str(lst)
    expected = '10'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    print('PASSED\n')


def test3():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20])
    repr_before = lst.debug_str_address()
    lst.reverse()
    repr_after = list(reversed(lst.debug_str_address()))

    #lst.debug_print_existing_nodes()
    assert repr_before == repr_after, f'Mismatch between expected=\n[{repr_after}] and result=\n[{repr_before}] in {func_name}'
    print('PASSED\n')


def test4():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20, 30])
    repr_before = lst.debug_str_address()
    lst.reverse()
    repr_after = list(reversed(lst.debug_str_address()))

    #lst.debug_print_existing_nodes()

    assert repr_before == repr_after, f'Mismatch between expected=\n[{repr_after}] and result=\n[{repr_before}] in {func_name}'
    print('PASSED\n')


def test5():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    lst = LinkedList([10, 20, 30, 40])
    repr_before = lst.debug_str_address()
    lst.reverse()
    repr_after = list(reversed(lst.debug_str_address()))

    #lst.debug_print_existing_nodes()

    assert repr_before == repr_after, f'Mismatch between expected=\n[{repr_after}] and result=\n[{repr_before}] in {func_name}'
    print('PASSED\n')
def test6():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    # اختبار قائمة تحتوي على قيم مكررة
    lst = LinkedList([10, 20, 10, 20, 10])
    repr_before = lst.debug_str_address()
    lst.reverse()
    repr_after = list(reversed(lst.debug_str_address()))

    assert repr_before == repr_after, f'Mismatch between expected=\n[{repr_after}] and result=\n[{repr_before}] in {func_name}'
    print('PASSED\n')


def test7():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    # اختبار قائمة طويلة (100 عنصر) للتأكد من عدم وجود مشاكل في الأداء أو الذاكرة
    lst = LinkedList(list(range(1, 101)))
    repr_before = lst.debug_str_address()
    lst.reverse()
    repr_after = list(reversed(lst.debug_str_address()))

    assert repr_before == repr_after, f'Mismatch in large list testing in {func_name}'
    print('PASSED\n')


def test8():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    # اختبار إضافة عنصر في النهاية بعد عملية العكس للتأكد من أن الـ tail تم تحديثه بشكل صحيح
    lst = LinkedList([1, 2, 3])
    lst.reverse()
    lst.insert_end(4)  # المفترض أن تصبح القائمة: 3 -> 2 -> 1 -> 4
    
    result = str(lst)
    expected = '3, 2, 1, 4'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    assert lst.tail.data == 4, "Tail pointer is not updated correctly after reverse"
    print('PASSED\n')


def test9():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name}')

    # اختبار إضافة عنصر في البداية بعد عملية العكس للتأكد من أن الـ head تم تحديثه بشكل صحيح
    lst = LinkedList([10, 20, 30])
    lst.reverse()
    lst.insert_front(40)  # المفترض أن تصبح القائمة: 40 -> 30 -> 20 -> 10
    
    result = str(lst)
    expected = '40, 30, 20, 10'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    assert lst.head.data == 40, "Head pointer is not updated correctly after reverse"
    print('PASSED\n')

def test10():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Double Reverse)')

    # Edge Case: عكس القائمة مرتين متتاليتين (يجب أن تعود القائمة لحالتها وترتيبها الأصلي في الذاكرة)
    lst = LinkedList([1, 2, 3, 4, 5])
    repr_before = lst.debug_str_address()
    
    lst.reverse()
    lst.reverse()
    
    repr_after = lst.debug_str_address()

    assert repr_before == repr_after, f'Mismatch in double reverse in {func_name}'
    assert lst.tail.data == 5 and lst.head.data == 1, "Head/Tail pointers corrupted after double reverse"
    print('PASSED\n')


def test11():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Emptying List Then Reverse)')

    # Edge Case: إفراغ القائمة تماماً باستخدام delete_front ثم محاولة عكسها
    lst = LinkedList([1, 2])
    lst.delete_front()
    lst.delete_front()
    
    # القائمة الآن فارغة (length == 0)، استدعاء reverse يجب ألا يسبب RunTime Error
    lst.reverse()
    
    assert str(lst) == '', f'List should be empty in {func_name}'
    assert lst.length == 0, f'Length should be 0 in {func_name}'
    assert lst.head is None and lst.tail is None, "Head/Tail should be None for empty list"
    print('PASSED\n')


def test12():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Delete Front After Reverse)')

    # Edge Case: حذف عنصر من البداية بعد عملية العكس للتأكد من أن الـ head الجديد يعمل بشكل سليم
    lst = LinkedList([10, 20, 30])
    lst.reverse()        # القائمة أصبحت: 30 -> 20 -> 10
    lst.delete_front()   # المفترض أن يحذف 30

    result = str(lst)
    expected = '20, 10'

    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    assert lst.head.data == 20, "Head pointer is not updated correctly after delete_front"
    assert lst.length == 2, "Length not updated properly"
    print('PASSED\n')


def test13():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Identical Values Address Swap)')

    # Edge Case: قائمة تحتوي على قيم متطابقة تماماً.
    # هذا الاختبار يضمن أن الكود يعكس عناوين الذاكرة (Pointers) فعلياً وليس فقط القيم.
    lst = LinkedList([5, 5, 5])
    repr_before = lst.debug_str_address()
    lst.reverse()
    
    # يجب أن تكون عناوين الذاكرة معكوسة تماماً
    repr_after = list(reversed(lst.debug_str_address()))

    assert repr_before == repr_after, f'Mismatch in identical values reverse in {func_name}'
    print('PASSED\n')


def test14():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Alternating Insert/Reverse/Insert)')

    # Edge Case: دمج عمليات الإضافة والعكس لاختبار استقرار الـ state الخاصة بالقائمة
    lst = LinkedList([1])
    lst.insert_end(2)     # 1 -> 2
    lst.reverse()         # 2 -> 1
    lst.insert_front(3)   # 3 -> 2 -> 1
    lst.reverse()         # 1 -> 2 -> 3
    lst.insert_end(4)     # 1 -> 2 -> 3 -> 4
    
    result = str(lst)
    expected = '1, 2, 3, 4'
    
    assert result == expected, f'Mismatch between expected=[{expected}] and result=[{result}] in {func_name}'
    assert lst.head.data == 1 and lst.tail.data == 4, "Pointers corrupted after complex operations"
    print('PASSED\n')
def test15():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (Internal Next Pointer Swap)')

    lst = LinkedList([10, 20, 30])
    
    # نحتفظ بمرجع (Reference) للعنصر الأوسط اللي قيمته 20
    # قبل العكس: 20 بتشاور على 30
    middle_node = lst.get_nth(2) 
    
    lst.reverse()
    
    # بعد العكس: القائمة بقت 30 -> 20 -> 10
    # المفروض دلوقتي الـ 20 تشاور على 10
    assert middle_node.next is not None, "Middle node 'next' shouldn't be None"
    assert middle_node.next.data == 10, f"Pointer failed! Expected 10, got {middle_node.next.data}"
    
    # والتأكد إن الـ tail (اللي كان head) الـ next بتاعه بـ None
    assert lst.tail.next is None, "Tail 'next' is not None after reverse, risk of infinite loop!"
    print('PASSED\n')
def test16():
    func_name = inspect.currentframe().f_code.co_name
    print(f'Testing {func_name} (get_nth Validation After Reverse)')

    lst = LinkedList([100, 200, 300, 400])
    lst.reverse()
    
    # القائمة أصبحت: 400 -> 300 -> 200 -> 100
    assert lst.get_nth(1).data == 400, "1st element should be 400"
    assert lst.get_nth(2).data == 300, "2nd element should be 300"
    assert lst.get_nth(4).data == 100, "4th element should be 100"
    
    # التأكد من عدم وجود عناصر وهمية بعد النهاية
    assert lst.get_nth(5) is None, "Out of bounds should return None"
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
    # Must see to insure no RTE
    print('ALL CASES PASSED')

