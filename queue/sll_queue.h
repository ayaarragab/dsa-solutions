#pragma once
#include <iostream>
#include "sll.h"

using namespace std;
template <typename t> class Queue {
  private:
  SinglyLinkedList<t> _list;

  public:
  void enqueue(t val) {
    _list.insert_end(val);
  }

  t front() {
    return _list.head->data;
  }

  t dequeue() {
    t data = front();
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