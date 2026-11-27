#include <iostream>
#include <queue>
using namespace std;

class sum_of_last_k_numbers {
private:

public:
  int size;
  int sum { 0 };
  queue<int> q;

  sum_of_last_k_numbers(int size) : size(size) {}

  bool isFull() { return size == q.size(); }

  int next(int num) {
    if (!isFull()) {
      sum += num;
      q.push(num);
      return sum;
    } else {
      int popped = q.front();
      q.pop();
      sum -= popped;
      q.push(num);
      sum += num;
      return sum;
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
