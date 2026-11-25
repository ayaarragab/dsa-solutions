#include <iostream>
#include <cassert>
#include <climits>
using namespace std;

class Stack {
private:
	struct Node {
		int data { };
		Node* next { };
		Node* prev { };	 // Previous node!

		Node(int data) : data(data) {}
	};

	Node *head { };
	Node *tail { };		// Points to Top
	Node *middle { };
	int length = 0;

public:
	~Stack() {
		while (!isEmpty())
			pop();
	}
	void display() {
		for (Node* cur = head; cur; cur = cur->next) {
			if (cur == middle)
				cout << "["<<cur->data<<"] ";
			else
				cout << ""<<cur->data<<" ";
		}
		cout << "\n";
	}

	void link(Node* first, Node*second) {
		if(first)
			first->next = second;
		if(second)
			second->prev = first;
	}

	void push(int value) {	// insert front
		Node* item = new Node(value);
		length += 1;

		if (!head)
			head = tail = item;
		else {
			link(item, head);
			head = item;
    
    if (!middle) {
      middle = head;
    } else if (length % 2 == 1) {
      middle = middle->prev;
    }
		}
	}

	int pop() {	// delete_front
		assert(!isEmpty());
		int result = head->data;
		Node* cur = head->next;
		length -= 1;
		delete head;
		head = cur;

		if(head)
			head->prev = nullptr;
		else if(!length)
			tail = nullptr;

    if (length % 2 == 0) {
      middle = middle->next;
    }

		return result;
	}

	int peek() {
		assert(!isEmpty());
		int element = head->data;
		return element;
	}

	int isEmpty() {
		return !head;
	}
};
