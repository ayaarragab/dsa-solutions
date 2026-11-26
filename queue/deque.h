#pragma once
#include <bits/stdc++.h>
using namespace std;

template <typename t> class deque {
public:
  int size{0};
  int front{0};
  int rear{0};
  t *array{};
  int added_elements{0};

  deque(int size): size(size) {
    array = new t[size];
  }

  int get_next_index(int index) {
    if (index == size)
      return 0;
    return ++index;
  }

  int get_prev_index(int index) {
    if (index == 0)
      return size - 1;
    return --index;
  }

  bool is_empty() {
    return added_elements == 0;
  }

  bool is_full() {
    return added_elements == size;
  }

  void enqueue_rear(t value) {
    if (!is_full()) {
      array[rear] = value;
      rear = get_next_index(rear);
      ++added_elements;
    }
  }

  void enqueue_front(t value) {
    if (!is_full()) {
      int prev_front = get_prev_index(front);
      array[prev_front] = value;
      front = prev_front;
    }
  }

  t dequeue_front() {
    if (!is_empty()) {
      t val = array[front];
      front = get_next_index(front);
      --added_elements;
      return val;
    }
  }

  t dequeue_rear() {
    if (!is_empty()) {
      t val = array[rear];
      rear = get_prev_index(rear);
      --added_elements;
      return val;
    }
  }

	void display() {
		cout << "Front " << front << " - rear " << rear << "\t";
		if (is_full())
			cout << "full";
		else if (is_empty()) {
			cout << "empty\n\n";
			return;
		}
		cout << "\n";

		for (int cur = front, step = 0; step < added_elements; ++step, cur = get_next_index(cur))
			cout << array[cur] << " ";
		cout << "\n\n";
	}
};