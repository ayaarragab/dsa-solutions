#include<iostream>
#include <vector>
using namespace std;

long long hash_string(string str, int n) {
  long long sum = 0;
  long long nn = n;
  for (int i = 0; i < str.length(); ++i)
    sum += ((sum * 26) + (str[i] - 'a')) % nn;
  return sum;
}



int main() {
  return 0;
}