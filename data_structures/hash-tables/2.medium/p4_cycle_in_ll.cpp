#include <iostream>
#include <unordered_set>
using namespace std;

struct Node {
  int val {};
  Node* next {};
  Node(int v): val(v) {}
};

struct LinkedList {
  Node* head {};
  Node* tail {};
  int num_of_elements {};
  void insert(int val) {
    Node* new_node = new Node(val);
    if (!head) {
      head = new_node;
      tail = new_node;
      tail->next = nullptr;
      return;
    }
    tail->next = new_node;
    tail = new_node;
    tail->next = nullptr;
    ++num_of_elements;
  }
  LinkedList(Node* head) : head(head), tail(head){
    tail->next = nullptr;
  }

  void print() {
    Node* curr = head;
    int n = num_of_elements + 1;
    while (n--) {
      cout << "Curr: " << curr->val << ", ";
      if (curr->next)
        cout << "Next: " << curr->next->val << endl;
      curr = curr->next;
    }
    cout << endl;
  }
};

void fix_cycle(LinkedList& l) {
  unordered_set<int> values;
  Node* curr = l.head;
  while (curr) {
    if (!values.insert(curr->val).second) {
      l.tail->next = nullptr;
      return;
    }
  }
}

int main() {
  LinkedList l(new Node(1));
  l.insert(2);
  l.insert(3);
  l.insert(4);
  l.tail->next = l.head; // create cycle

  l.print();

  fix_cycle(l);

  l.print();

  return 0;
}