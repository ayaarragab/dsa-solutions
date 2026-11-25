#include <iostream>
#include "sll.h"

using namespace std;
template <typename t> class Stack {
  private:
  SinglyLinkedList<t> _list;

  public:
  void push(t val) {
    _list.insert_end(val);
  }

  t peek() {
    return _list.get_tail()->data;
  }

  t pop() {
    t data = peek();
    _list.delete_end();
    return data;
  }

  bool isEmpty() {
    return _list.length == 0;
  }
};