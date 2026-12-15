#include <iostream>
#include <stack>
using namespace std;

class Queue{

  public:
  int size { 0 };
  int added_elements { 0 };
  stack<int> s1;
  stack<int> s2;

  private:
  
  void _add_to_s2() {
    stack<int> temp_stack(s1);
    while (!temp_stack.empty()) {
      s2.push(temp_stack.top());
      temp_stack.pop();
    }
  }
  
  public:
  Queue(int size): size(size) {}

  bool is_empty() {
    return added_elements == 0;
  }

  bool is_full() {
    return added_elements == size - 1;
  }

  void push(int val){
    if (!is_full())
      s1.push(val);
    else
      cout << "Queue is full \n";
  }

  int pop(int val){
    _add_to_s2();
    
    if (!is_empty()) {
      return s2.top();
      s2.pop();
    }
    else {
      cout << "Queue is empty \n";
      return -1;
    }
  }

};