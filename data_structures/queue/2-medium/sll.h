#pragma once
#include <iostream>
using namespace std;

template <typename t> class SinglyLinkedList {
private:
  class Node {
  public:
    t data{};
    Node *next;
    Node(t data, Node *next = nullptr) : data(data), next(next) {}
  };

public:
  Node *head{};
  int length;
  SinglyLinkedList(Node *head) : head(head), length(0) {}
  SinglyLinkedList() : length(0) {}

  Node *get_tail() {
    if (!head)
      return nullptr;

    Node *curr = head;

    while (curr->next)
      curr = curr->next;

    return curr;
  }

  void insert_first(t data) {
    Node *new_node = new Node(data);
    new_node->next = head;
    head = new_node;
    ++length;
  }

  void delete_first() {
    if (!head)
      return;
    Node *old_head = head;
    head = head->next;
    old_head->next = nullptr;
    delete old_head;
    --length;
  }

  void insert_end(t val) {
    Node *new_node = new Node(val);
    if (!head) {
      head = new_node;
    } else {
      Node *tail = get_tail();
      tail->next = new_node;
    }
    ++length;
  }
  void delete_end() {
    if (!head)
      return;

    if (!head->next) {
      delete head;
      head = nullptr;
    } else {
      Node *curr = head;

      while (curr->next->next)
        curr = curr->next;

      delete curr->next;
      curr->next = nullptr;
    }

    --length;
  }

  void print() {
    Node* curr = head;

    while (curr) {
      if (!curr->next) {
        cout << "[" << curr->data << "]\n";
        break;
      }
      cout << "[" << curr->data << "], ";
      curr = curr->next;
    }
  }
};