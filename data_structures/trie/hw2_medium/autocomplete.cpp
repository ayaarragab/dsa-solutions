#include <bits/stdc++.h>
#include <type_traits>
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
  Trie* get_prefix_node(const string& prefix, int idx = 0) {
    if (idx == prefix.length())
      return this;
    int pos = prefix[idx] - 'a';
    if (child[pos])
      child[pos]->get_prefix_node(prefix, idx + 1);
    return child[pos];
  }

  void _autocomplete(Trie* root, vector<string>& res, const string& prefix, string curr_str, bool& first_time) {
    if (root->is_leaf)
      res.push_back(curr_str);
    
    for (int i = 0; i < MAX_CHAR; ++i) {
      if (root->child[i]) {
          if (first_time) {
            first_time = !first_time;
            _autocomplete(root->child[i], res, prefix, curr_str, first_time);      
          } else {
            _autocomplete(root->child[i], res, prefix, curr_str + char(i + 'a'), first_time);      
          }
      }
    }
  }
  void autocomplete(vector<string>& res, const string& prefix) {
    Trie* root = get_prefix_node(prefix);
    bool first_time = true;
    _autocomplete(root, res, prefix, prefix, first_time);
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
	root.insert("abf");
	root.insert("ab");
	root.insert("xyz");

  vector<string> vec;

  root.autocomplete(vec, "ab");
  print_trie(vec);
	return 0;
}