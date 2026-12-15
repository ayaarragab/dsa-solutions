#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>
#include <unordered_set>
using namespace std;


int get_unique_annagrams(const string &str) {
  unordered_set<string> substrings;
  for (int i = 0; i < str.length(); ++i) {
    for (int j = i; j < str.length(); ++j) {
      string s = str.substr(i, j - i + 1);
      sort(s.begin(), s.end());
      substrings.insert(s);
    }
  }
  return substrings.size();
}


int main() {
  string s = "aabade";

  cout << get_unique_annagrams(s) << endl;
  return 0;
}