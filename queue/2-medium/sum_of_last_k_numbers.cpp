#include <iostream>
#include <queue>
using namespace std;

class sum_of_last_k_numbers {
private:
  int _get_sum() {
    queue<int> copy_queue(q);
    int sum = 0;
    while (!copy_queue.empty()) {
      sum += copy_queue.front();
      copy_queue.pop();
    }
    return sum;
  }

public:
  int size;
  queue<int> q;

  sum_of_last_k_numbers(int size) : size(size) {}

  bool isFull() { return size == q.size(); }

  int next(int num) {
    if (!isFull()) {
      q.push(num);
      return _get_sum();
    } else {
      q.pop();
      q.push(num);
      return _get_sum();
    }
  }
};

int main() {
  sum_of_last_k_numbers processor(4);

  int num;
  while (cin >> num)
    cout << "\nCurrent sum is: " << processor.next(num) << "\n";

  return 0;
}
