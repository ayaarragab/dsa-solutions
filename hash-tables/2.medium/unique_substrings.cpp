#include <bits/stdc++.h>
using namespace std;

int num_of_distinct_substrings(string str) {
  unordered_set<string> distinct_substrings;

  for (int i = 0; i < str.length(); ++i) {
    for (int j = i; j < str.length(); ++j)
      distinct_substrings.insert(str.substr(i, j - i + 1));
  }
  return distinct_substrings.size();
}

int main() {
  cout << num_of_distinct_substrings("abcdef") << endl;
  return 0;
}