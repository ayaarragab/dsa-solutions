#include <cstring>
#include <iostream>
using namespace std;
/**
  This solution is still O(L^3)
  As we are using .substr() which is O(count)
  We have to figure out a way to insert in the trie character by character, 
  not to have the complexisty of .substr()
*/
class Trie {
public:
  Trie *child[26];
  bool is_leaf{};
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

private:
  void _count_words(int &count) {
    if (is_leaf)
      count += 1;

    for (int i = 0; i < 26; ++i) {
      if (child[i])
        child[i]->_count_words(count);
    }
  }

public:
  int count_words() {
    int count = 0;
    _count_words(count);
    return count;
  }
};

int num_of_distinct_substrings(string str) {
  Trie trie;
  for (int i = 0; i < str.length(); ++i) {
    for (int j = i; j < str.length(); ++j) {
      trie.insert(str.substr(i, j - i + 1));
    }
  }
  return trie.count_words();
}

int main() {
  cout << num_of_distinct_substrings("aaab") << endl;
  return 0;
}