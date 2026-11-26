#include "sll_queue.h"

class PriorityQueue {
private:
  Queue<int>* _q1;
  Queue<int>* _q2;
  Queue<int>* _q3;
  int added_elements { 0 };
  int size { 0 };
  Queue<int>* get_queue(int priority) {
    if (priority == 1)
      return _q1;
    else if (priority == 2)
      return _q2;
    return _q3;
  }

public:
  PriorityQueue(int size): size(size) {
    _q1 = new Queue<int>(size);
    _q2 = new Queue<int>(size);
    _q3 = new Queue<int>(size);

  }

  void enqueue(int task_id, int priority) {
    if (!isFull()) {
      Queue<int>* queue = get_queue(priority);
      queue->enqueue(task_id);
      ++added_elements;
    }
  }

  int dequeue() {
    if (!isEmpty()) {
      --added_elements;
      if (!_q3->isEmpty())
        return _q3->dequeue();
      else if (!_q2->isEmpty())
        return _q2->dequeue();
      return _q1->dequeue();
    }
  }

  void display() {
    cout << "Priority 1 tasks: ";
    _q1->display();
    cout << "Priority 2 tasks: ";
    _q2->display();
    cout << "Priority 3 tasks: ";
    _q3->display();
  }

  bool isEmpty() {
    return added_elements == 0;
  }

  bool isFull() {
    return added_elements == size - 1;
  }
};

int main() {


	PriorityQueue tasks(8);

	tasks.enqueue(1131, 1);
	tasks.enqueue(3111, 3);
	tasks.enqueue(2211, 2);
	tasks.enqueue(3161, 3);

	tasks.display();
	//Priority #3 tasks: 3111 3161
	//Priority #2 tasks: 2211
	//Priority #1 tasks: 1131

	cout << tasks.dequeue() << "\n";	// 3111
	cout << tasks.dequeue() << "\n";	// 3161

	tasks.enqueue(1535, 1);
	tasks.enqueue(2815, 2);
	tasks.enqueue(3845, 3);
	tasks.enqueue(3145, 3);

	tasks.display();
	//Priority #3 tasks: 3845 3145
	//Priority #2 tasks: 2211 2815
	//Priority #1 tasks: 1131 1535

	while (!tasks.isEmpty())
		cout << tasks.dequeue() << " ";
	// 3845 3145 2211 2815 1131 1535

	return 0;
}