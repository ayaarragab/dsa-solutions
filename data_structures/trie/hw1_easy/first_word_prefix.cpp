#include <bits/stdc++.h>
using namespace std;

class Trie {
private:
  static const int MAX_CHAR = 26;
  Trie *child[MAX_CHAR];
  bool is_leaf { };
  string _first_word_prefix(const string &str, int idx = 0) {
    if (idx == str.length())
      return "";
    int pos = str[idx] - 'a';
    if (!child[pos])
      return str;
    if (child[pos]->is_leaf)
      return str.substr(0, idx + 1);
    return child[pos]->_first_word_prefix(str, idx + 1);
  }
public:
	Trie() {
		memset(child, 0, sizeof(child));
	}
  void insert(string s, int idx = 0) {
    if (idx == s.length())
      return;
    
    int pos = s[idx] - 'a';
    if (!child[pos])
      child[pos] = new Trie();
    
    if (idx == s.length() - 1)
      child[pos]->is_leaf = true;
    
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
  string first_word_prefix(const string &str) {
    return _first_word_prefix(str);
  }
};

int main() {
	Trie root;

	
	root.insert("xyz");
	root.insert("xyzabcd");
  root.insert("xyzf");
	root.insert("xn");
	root.insert("ab");
	root.insert("abcd");
	root.insert("a");

  cout << root.first_word_prefix("xyzabcd") << endl;

	return 0;
}