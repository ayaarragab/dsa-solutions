#include <iostream>
#include "stack_sll.h"
#include <cctype>
#include <math.h>
#include <string>
using namespace std;


int evaluate(int a, int b, char c) {
  switch (c) {
    case '+':
      return b + a;
    case '-':
      return b - a;
    case '*':
      return b * a;
    case '/':
      return b / a;
    case '^':
      return pow(b, a);
  }
  return 1;
}

int evaluate_postfix(string postfix) {
  Stack<string> stk;
  for (int i = 0; i < postfix.length(); ++i) {
    string s{postfix[i]};
    if (isdigit(postfix[i]))
      stk.push(s);
    else {
      int a = stk.pop().at(0) - '0';
      int b = stk.pop().at(0) - '0';
  
      stk.push(to_string(evaluate(a, b, postfix[i])));
    }
  }
  return stoi(stk.pop());
}

int main() {
  cout << evaluate_postfix("52/") << endl;
  int res = evaluate_postfix("12+3+");
  cout << res << endl;
  cout << evaluate_postfix("23*4+") << endl;
  cout << evaluate_postfix("135*+72/-") << endl;
  cout << evaluate_postfix("432^^") << endl;
  return 0;
}