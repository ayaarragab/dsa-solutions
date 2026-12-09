#include <bits/stdc++.h>
#include <vector>
using namespace std;

class Trie {
private:
  static const int MAX_CHAR = 26;
  Trie *child[MAX_CHAR];
  bool is_leaf{};
  vector<string> _get_suffixes(string s) {
    vector<string> res;

    for (int i = 0; i < s.length(); ++i)
      res.push_back(s.substr(i, s.length()));

    return res;
  }

public:
  Trie() { memset(child, 0, sizeof(child)); }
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

  void find_all_substrings(vector<string> &res, vector<string> &queries,
                           const string &input) {
    vector<string> suffixes = _get_suffixes(input);

    for (string s : suffixes)
      insert(s);
    for (string s : queries) {
      if (prefix_exists(s))
        res.push_back(s);
    }
  }
};

int main() {
  Trie root;
  vector<string> queries = {"xy", "ab", "t", "yz"};

  string s = "heyabcdtwxyw";

  vector<string> res;

  root.find_all_substrings(res, queries, s);

  for (int i = 0; i < (int)res.size(); ++i)
    cout << res[i] << endl;

  return 0;
}