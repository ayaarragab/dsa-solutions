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

  void insert_iteratively(string s) {
    Trie* curr = this;
    for (int i = 0; i < s.length(); ++i) {
      int pos = s[i] - 'a';
      if (!curr->child[pos])
        curr->child[pos] = new Trie();  
      curr = curr->child[pos];      
    }
    curr->is_leaf = true;
  }

  bool word_exists_iteratively(string s) {
    Trie* curr = this;
    for (int i = 0; i < s.length(); ++i) {
      int pos = s[i] - 'a';
      if (!curr->child[pos])
        return false;
      curr = curr->child[pos];
    }
    return curr->is_leaf;
  }
};

int main() {
	Trie root;

	root.insert_iteratively("abcd");
	root.insert_iteratively("xyz");
	root.insert_iteratively("abf");
	root.insert_iteratively("xn");
	root.insert_iteratively("ab");
	root.insert_iteratively("bcd");

	cout << root.word_exists_iteratively("xyz") << "\n";
	cout << root.word_exists_iteratively("xy") << "\n";
	cout << root.word_exists_iteratively("xy") << "\n";

	return 0;
}