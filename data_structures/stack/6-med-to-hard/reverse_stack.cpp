#include <iostream>
#include <cassert>
using namespace std;

class Stack {
private:
	int size { };
	int top { };
	int* array { };
public:
	Stack(int size) :
			size(size), top(-1) {
		array = new int[size];
	}

	~Stack() {
		delete[] array;
	}

	void push(int x) {
		assert(!isFull());
		array[++top] = x;
	}

	int pop() {
		assert(!isEmpty());
		return array[top--];
	}

	int peek() {
		assert(!isEmpty());
		return array[top];
	}

	int isFull() {
		return top == size - 1;
	}

	int isEmpty() {
		return top == -1;
	}

	void display() {
		for (int i = top; i >= 0; i--)
			cout << array[i] << " ";
		cout << "\n";
	}


	void insert_at_bottom(int x) { 
    if (isEmpty()) {
      push(x);
      return;
    }
    int res = pop();
    insert_at_bottom(x);
    push(res);
  }

  void reverse() {
		if (isEmpty())
			return;
		int res = pop();
		reverse();
		insert_at_bottom(res);
	}
};

int main() {

	Stack stk(10);
	stk.push(1);
	stk.push(2);
	stk.push(3);
	stk.display();	// 3 2 1
	stk.reverse();
	stk.display();	// 1 2 3

	return 0;
}
