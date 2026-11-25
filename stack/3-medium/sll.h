#include <iostream>
using namespace std;

template <typename t> class SinglyLinkedList {
private:
  class Node {
  public:
    t data {};
    Node *next;
    Node(t data, Node* next = nullptr): data(data) {}
  };
public:
  Node *head {};
  int length;
  SinglyLinkedList(Node *head) : head(head), length(0) {}
  SinglyLinkedList() : length(0) {}

  Node* get_tail() {
    Node* curr = head;
    while (curr->next)
      curr = curr->next;
    return curr;
  }

  void insert_first(t data) {
    Node* new_node = new Node(data);
    if (!head)
      head = new_node;
    new_node->next = head;
    head = new_node;
    ++length;
  }

  void delete_first() {
    if (!head)
      return;
    Node* old_head = head;
    head = head->next;
    old_head->next = nullptr;
    delete old_head;
    --length;
  }

  void insert_end(t val) {
    insert_first(0);
    Node *tail = get_tail();
    Node* new_node = Node(val);
    tail->next = new_node;
    delete_first();
    ++length;
  }

  void delete_end() {
    insert_first(0);
    Node* curr = head;
    while (curr->next && curr->next->next)
      curr = curr->next;
    Node* to_be_deleted = curr->next;
    curr->next = nullptr;
    delete to_be_deleted;
    --length;
  }
};