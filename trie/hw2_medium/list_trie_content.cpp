#include <bits/stdc++.h>
#include <string>
#include <vector>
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
  
  bool search(string s, int idx = 0) {
    if (idx == s.length())
      return is_leaf;
    int pos = s[idx] - 'a';
    if (!child[pos])
      return false;
    return child[pos]->search(s, idx + 1);
  }

  bool prefix_exists(string s, int idx = 0) {
    if (idx == s.length())
      return true;
    int pos = s[idx] - 'a';
    if (!child[pos])
      return false;
    return child[pos]->prefix_exists(s, idx + 1);
  }

  void get_content(vector<string>& res, string curr = "") {
    if (is_leaf)
      res.push_back(curr);
    
    for (int i = 0; i < MAX_CHAR; ++i) {
      if (child[i])
        child[i]->get_content(res, curr + char(i + 'a'));
    }
  }
};

void print_trie(const vector<string>& res) {
  for (string s: res) {
    cout << s << endl;
  }
}

int main() {
	Trie root;

	root.insert("abcd");
	root.insert("xyz");
	root.insert("abf");
	root.insert("xn");
	root.insert("ab");
	root.insert("bcd");

  vector<string> vec;
  root.get_content(vec);
  print_trie(vec);
	return 0;
}