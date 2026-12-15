#pragma once
#include <iostream>
#include "sll.h"

using namespace std;
template <typename t> class Stack {
  private:
  SinglyLinkedList<t> _list;

  public:
  void push(t val) {
    _list.insert_first(val);
  }

  t peek() {
    return _list.head->data;
  }

  t pop() {
    t data = peek();
    _list.delete_first();
    return data;
  }

  bool isEmpty() {
    return _list.length == 0;
  }
	
  void display() {
    _list.print();
	}
};