#include "sll_queue.h"
#include <iostream>
using namespace std;

class Stack {
private:
  Queue<int>* _queue;
  int size { 0 };
public:
  Stack(int size): size(size) {
    _queue = new Queue<int>(size);
  };
  void push(int val) {
    _queue->enqueue_front(val);
  }
  int pop() {
    return _queue->dequeue();
  }
  bool isEmpty() {
    return _queue->isEmpty();
  }
  bool isFull() {
    return !_queue->isEmpty();
  }
  bool peek() {
    return _queue->rear();
  }
};

int main() {
	Stack stk(3);
	stk.push(10);
	stk.push(20);
	stk.push(30);

	while (!stk.isEmpty()) {
		cout << stk.peek() << " ";
		stk.pop();
	} // 30 20 10

	return 0;
}
