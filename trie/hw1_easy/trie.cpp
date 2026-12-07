#include <bits/stdc++.h>
using namespace std;

class Trie {
private:
  static const int MAX_CHAR = 26;
  Trie *child[MAX_CHAR];

public:
  void insert(string s, int idx = 0) {
    if (idx == s.length())
      return;
    int pos = s[idx] - 'a';
    if (!child[pos])
      child[pos] = new Trie();
    child[pos]->insert(s, idx + 1);
  }
};