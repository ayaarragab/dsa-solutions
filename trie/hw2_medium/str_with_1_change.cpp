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

  bool exists_with_single_change(string &s) {
    if (search(s))
      return false;
    for (int i = 0; i < s.length(); ++i) {
      char org = s[i];
      for (char c = 'a'; c <= 'z'; ++c) {
        s[i] = c;
        
        if (c == org)
          continue;
        
        if (search(s))
          return true;
      }
      s[i] = org;
    }
    return false;
  }

  bool exists_with_single_change_efficient(string &s, int count = 1, int idx = 0) {
    if (idx == s.length())
      return !count;
    
    int pos = s[idx] - 'a';
    if (child[pos])
      child[pos]->exists_with_single_change_efficient(s, count, idx + 1);
    
    for (int i = 0; i < 26; ++i) {
      if (child[i]) {
        if (i != s[idx] - 'a')
          child[i]->exists_with_single_change_efficient(s, count - 1, idx + 1);
        else
          child[i]->exists_with_single_change_efficient(s, count, idx + 1);
      }
    }
    return !count;
  }
};

void print_trie(const vector<string>& res) {
  for (string s: res) {
    cout << s << endl;
  }
}

int main() {
	Trie root;
  vector<string> vec = { "leetcode" };
  for (string s: vec)
    root.insert(s);
  string s = "leercode";
  cout << root.exists_with_single_change(s) << endl;
	return 0;
}