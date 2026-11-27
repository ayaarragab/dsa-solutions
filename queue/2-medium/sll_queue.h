#pragma once
#include <iostream>
#include "sll.h"

using namespace std;
template <typename t> class Queue {
  private:
  SinglyLinkedList<t> _list;
  int size;
  public:
  Queue(int size): size(size) {}
  void enqueue(t val) {
    _list.insert_end(val);
  }

  void enqueue_front(t val) {
    _list.insert_first(val);
  }

  t front() {
    return _list.head->data;
  }

  t rear() {
    return _list.get_tail()->data;
  }

  t dequeue() {
    t data = front();
    _list.delete_first();
    return data;
  }

  t dequeue_rear() {
    t data = rear();
    _list.delete_end();
    return data;
  }

  bool isEmpty() {
    return _list.length == 0;
  }
	
  bool isFull() {
    return _list.length == size;
  }

  void display() {
    _list.print();
	}
};