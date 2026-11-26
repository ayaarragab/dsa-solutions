#pragma once
#include <bits/stdc++.h>
using namespace std;

template <typename t> class CircularQueue {
public:
  int size{0};
  int front{0};
  int rear{0};
  t *array{};
  int added_elements{0};

  CircularQueue(int size): size(size) {
    array = new t[size];
  }

  int get_next_index(int index) {
    if (index == size)
      return 0;
    return ++index;
  }

  bool is_empty() {
    return added_elements == 0;
  }

  bool is_full() {
    return added_elements == size;
  }

  void enqueue(t value) {
    if (!is_full()) {
      array[rear] = value;
      rear = get_next_index(rear);
      ++added_elements;
    }
  }

  t dequeue() {
    if (!is_empty()) {
      t val = array[front];
      front = get_next_index(front);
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