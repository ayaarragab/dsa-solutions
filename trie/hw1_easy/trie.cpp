#include <bits/stdc++.h>
using namespace std;

class Trie {
private:
  static const int MAX_CHAR = 26;
  Trie *child[MAX_CHAR];
  bool is_leaf { };

public:
	Trie() {
		// set an array to 0s. Here pointers to null
		memset(child, 0, sizeof(child));
	}
  void insert(string s, int idx = 0) {
    if (idx == s.length())
      return;
    int pos = s[idx] - 'a';
    if (!child[pos])
      child[pos] = new Trie();
    child[pos]->insert(s, idx + 1);
  }
};