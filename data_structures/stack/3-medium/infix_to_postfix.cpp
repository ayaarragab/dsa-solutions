#include <iostream>
#include <cctype>
#include "stack_sll.h"
using namespace std;

int get_precedence(char op) {
  if (op == '+' || op == '-')
    return 1;
  else if (op == '*' || op == '/')
    return 2;
  return 0;
}

string infix_to_postfix(const string &infix) {
  Stack<char> operators;
  string postfix = "";
  for (int i = 0; i < infix.length(); i++) {
    if (isdigit(infix[i])) {
      postfix += infix[i];
    } else {
      while (!operators.isEmpty() && get_precedence(operators.peek()) >= get_precedence(infix[i])) {
        postfix += operators.pop();
      }
      operators.push(infix[i]);
    }
  }
  while (!operators.isEmpty())
    postfix += operators.pop();
  
  return postfix;
}

int main() {
  cout << infix_to_postfix("1+3*5-8/2") << endl;
  return 0;
}