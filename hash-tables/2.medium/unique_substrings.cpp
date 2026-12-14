#include <bits/stdc++.h>
using namespace std;

/**
  O(L^3), why?
  - We loop on the string letters (L times)
  - We get all substrings starts with each letter (L * L)
  - Then we insert in unordered set which is based on hashing, and hashing strings is O(L)
  L*L*L = L^3 
*/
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