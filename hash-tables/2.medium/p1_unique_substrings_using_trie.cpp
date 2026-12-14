#include <cstring>
#include <iostream>
using namespace std;
/**
  This solution is O(L^2)
  We've got rid of additional complexity of .substr()
  by inserting substrings, as letter paths, letter by letter, setting each letter node's is_leaf to true
  inserting letter is O(1)
  So total time complexity now is O(L^2)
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

  Trie* insert_char(char c) {
    int pos = c - 'a';

    if (!child[pos])
      child[pos] = new Trie();
    return child[pos];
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
    Trie* curr = &trie;
    for (int j = i; j < str.length(); ++j) {
      curr = curr->insert_char(str[j]);
      curr->is_leaf = true;
    }
  }
  return trie.count_words();
}

int main() {
  cout << num_of_distinct_substrings("aaab") << endl;
  return 0;
}