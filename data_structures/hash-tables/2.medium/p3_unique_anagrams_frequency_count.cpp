#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>
#include <unordered_set>
using namespace std;

struct VectorHash {
    size_t operator()(const std::vector<int>& v) const {
        hash<int> hasher;
        size_t seed = 0;
        for (int i : v)
            seed ^= hasher(i) + 0x9e3779b9 + (seed<<6) + (seed>>2);
        return seed;
    }
};


int get_unique_annagrams(const vector<string> &substrings) {
  unordered_set<vector<int>, VectorHash> anagrams;
  for (const string &s : substrings) {
    vector<int> freq(26);
    for (const char c: s)
     ++freq[c - 'a'];
    anagrams.insert(freq);
  }
  return (int) anagrams.size();
}

vector<string> get_substrings(const string &str) {
  vector<string> substrings;
  for (int i = 0; i < str.length(); ++i) {
    for (int j = i; j < str.length(); ++j) {
      string s = str.substr(i, j - i + 1);
      sort(s.begin(), s.end());
      substrings.push_back(s);
    }
  }
  return substrings;
}


int main() {
  string s = "aabade";
  vector<string> substrings = get_substrings(s);
  cout << get_unique_annagrams(substrings) << endl;
  return 0;
}