#include<iostream>
#include <utility>
#include <vector>
using namespace std;

int hash_string(string str, int n) {
  long long sum = 0;
  long long nn = n;
  for (int i = 0; i < str.length(); ++i) {
    if (isupper(str[i]))
      sum += ((sum * 26) + (str[i] - 'A')) % nn;
    else if (islower(str[i]))
      sum += ((sum * 26) + (str[i] - 'a')) % nn;
    else if (isdigit(str[i]))
      sum += ((sum * 26) + (str[i] - '0')) % nn;
  }
  return (int)sum;
}