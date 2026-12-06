#include <bits/stdc++.h>
using namespace std;

class Task {
  public:
  int task_id { 0 };
  int priority { 0 };

  Task(int task_id, int priority): task_id(task_id), priority(priority) {}
  Task() {}
};

class MaxHeap {
private:
  int _length{0};
  Task *_array{};
  int _added_elements{0};

  int _get_parent_index(int child_index) {
    return (child_index - 1) / 2;
  }

  int _left(int par_idx) {
    return (par_idx * 2) + 1;
  }

  int _right(int par_idx) {
    return (par_idx * 2) + 2;
  }

  void _swap(Task &a, Task &b) {
    Task temp = a;
    a = b;
    b = temp;
  }
  void _print(int i, Task* &arr) {
    if (i >= _added_elements) {
      cout << endl;
      return;
    }
    cout << "[" << arr[i].task_id << "]";
    if (i != _added_elements - 1)
      cout << ", ";
    _print(++i, arr);
  }

  int _get_max_index(int i, int j) {
    if (_array[i].priority >= _array[j].priority)
      return i;
    return j;
  }

public:
  MaxHeap(int length) : _length(length) { _array = new Task[_length]; }
  ~MaxHeap() {
    delete[] _array;
    _length = 0;
  }
  bool empty() { return _added_elements == 0; }
  bool full() { return _added_elements == _length; }
  
  void push(int task_id, int priority) {
    if (!full()) {
      _array[_added_elements].priority = priority;
      _array[_added_elements].task_id = task_id;
      heapify(_added_elements++);
    }
  }
  
  void pop() {
    if (!empty()) {
      _array[0] = _array[--_added_elements];
      heapify_down(0);
    }
  }
  int top() { return (!empty() ? _array[0].task_id : -1); }

  void heapify(int child_idx) {
    if (child_idx == 0)
      return;

    int par_idx = _get_parent_index(child_idx);

    if (_array[par_idx].priority >= _array[child_idx].priority)
      return;

    
    _swap(_array[child_idx], _array[par_idx]);

    child_idx = par_idx;

    heapify(child_idx);
  }

  void heapify_down(int parent_idx) {
    if (parent_idx == _added_elements - 1)
      return;

    int left = _left(parent_idx);
    int right = _right(parent_idx);
    int max_child_idx;
    if (left == -1 || left > _added_elements - 1)
      return;
    
    if (right == -1 || right > _added_elements - 1)
      max_child_idx = left;
    else
      max_child_idx = _get_max_index(left, right);
    
    if (_array[parent_idx].priority >= _array[max_child_idx].priority)
      return;
    
    _swap(_array[max_child_idx], _array[parent_idx]);
    
    heapify_down(max_child_idx);
  }

  void print() {
    cout << "Heap: " << endl;
    _print(0, _array);
  }
};

class PriortyQueue {
  private:
  MaxHeap _heap;

  public:
  PriortyQueue(int length): _heap(length) {}
  
  void enqueue(int task_id, int priority) {
    _heap.push(task_id, priority);
  }

  void dequeue() {
    _heap.pop();
  }

  void print() {
    _heap.print();
  }
};

int main() { 
  PriortyQueue* pq = new PriortyQueue(4);
  
  pq->enqueue(1131, 1);
  pq->enqueue(3111, 3);
  pq->enqueue(2211, 2);
  pq->enqueue(3161, 3);

  pq->print();
  
  pq->dequeue();
  pq->dequeue();
  pq->dequeue();
  
  pq->print();
  
  return 0; 
}