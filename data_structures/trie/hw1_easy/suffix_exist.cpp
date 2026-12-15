#include <algorithm>
#include <bits/stdc++.h>
using namespace std;

class trie {
private:
  static const int MAX_CHAR = 26;
  trie* child[MAX_CHAR];
  bool isLeaf {};
public:
  trie() {
    memset(child, 0, sizeof(child));
  }
  
  void insert(string s) {
    reverse(s.begin(), s.end());
    if (!s.length())
      return;
    trie *curr = this;
    int pos = s[0] - 'a';
    if (!curr->child[pos])
      curr->child[pos] = new trie();
    
    if (s.length() == 1)
      curr->isLeaf = true;
    string substring = s.substr(1, s.length());
    reverse(substring.begin(), substring.end());
    
    curr->child[pos]->insert(substring);
  }

  bool suffix_exists(string suffix) {
    reverse(suffix.begin(), suffix.end());
    
    if (!suffix.length())
      return true;
    
    trie *curr = this;
    
    int pos = suffix[0] - 'a';
    
    if (!curr->child[pos])
      return false;
    
    return curr->child[pos]->suffix_exists(suffix.substr(1, suffix.length()));
  }
};

int main() {
	trie root;

	root.insert("abcd");
	root.insert("xyz");
	root.insert("abf");
	root.insert("xn");
	root.insert("ab");
	root.insert("bcd");

	cout << root.suffix_exists("cd") << "\n";
	cout << root.suffix_exists("cc") << "\n";

	return 0;
}
