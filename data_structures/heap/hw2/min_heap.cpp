#include <bits/stdc++.h>
#include <iostream>
using namespace std;

class MinHeap {
private:
  int _length{0};
  int *_array{};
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

  void _swap(int &a, int &b) {
    int temp = a;
    a = b;
    b = temp;
  }
  void _print(int i, int* &arr) {
    if (i >= _added_elements) {
      cout << endl;
      return;
    }
    cout << "[" << arr[i] << "]";
    if (i != _added_elements - 1)
      cout << ", ";
    _print(++i, arr);
  }

  int _get_min_index(int i, int j) {
    if (_array[i] <= _array[j])
      return i;
    return j;
  }

public:
  MinHeap(int length) : _length(length) { _array = new int[_length]; }
  ~MinHeap() {
    delete[] _array;
    _length = 0;
  }
  bool empty() { return _added_elements == 0; }
  bool full() { return _added_elements == _length; }
  void push(int val) {
    if (!full()) {
      _array[_added_elements] = val;
      heapify(_added_elements++);
    }
  }
  void pop() {
    if (!empty()) {
      _array[0] = _array[--_added_elements];
      heapify_down(0);
    }
  }
  int top() { return (!empty() ? _array[0] : -1); }

  void heapify(int child_idx) {
    if (child_idx == 0)
      return;

    int par_idx = _get_parent_index(child_idx);

    if (_array[par_idx] <= _array[child_idx])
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
    int min_child_idx;
    if (left == -1 || left > _added_elements - 1)
      return;
    
    if (right == -1 || right > _added_elements - 1)
      min_child_idx = left;
    else
      min_child_idx = _get_min_index(left, right);
    
    if (_array[parent_idx] <= _array[min_child_idx])
      return;
    
    _swap(_array[min_child_idx], _array[parent_idx]);
    
    heapify_down(min_child_idx);
  }

  void print() {
    cout << "Heap: " << endl;
    _print(0, _array);
  }
};

int main() { 
  MinHeap* h = new MinHeap(4);
  h->push(5);
  h->push(4);
  h->push(3);
  h->push(2);

  h->print();
  
  h->pop();
  
  h->print();
  return 0; 
}