#include <bits/stdc++.h>
using namespace std;

class Trie {
private:
  static const int MAX_CHAR = 26;
  Trie *child[MAX_CHAR];
  bool is_leaf { };

public:
	Trie() {
		memset(child, 0, sizeof(child));
	}
  void insert(string s, int idx = 0) {
    if (idx == s.length()) {
      is_leaf = true;
      return;
    }
    int pos = s[idx] - 'a';
    if (!child[pos])
      child[pos] = new Trie();
    child[pos]->insert(s, idx + 1);
  }
  
  bool word_exists(string s, int idx = 0) {
    if (idx == s.length())
      return is_leaf;
    int pos = s[idx] - 'a';
    if (!child[pos])
      return false;
    return child[pos]->word_exists(s, idx + 1);
  }

  bool prefix_exists(string s, int idx = 0) {
    if (idx == s.length())
      return true;
    int pos = s[idx] - 'a';
    if (!child[pos])
      return false;
    return child[pos]->prefix_exists(s, idx + 1);
  }
};

int main() {
	Trie root;

	root.insert("abcd");
	root.insert("xyz");
	root.insert("abf");
	root.insert("xn");
	root.insert("ab");
	root.insert("bcd");

	cout << root.word_exists("xyz") << "\n";
	cout << root.word_exists("xy") << "\n";
	cout << root.prefix_exists("xy") << "\n";

	return 0;
}