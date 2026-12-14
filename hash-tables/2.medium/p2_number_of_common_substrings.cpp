#include <iostream>
#include <cstring>
using namespace std;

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

  bool search(string s, int idx = 0) {
    if (idx == s.length() && is_leaf)
      return true;

    int pos = s[idx] - 'a';
    if (child[pos])
      return child[pos]->search(s, idx + 1);
    else
      return false;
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

  void _compare(Trie* trie2, int &common_words) {
    if (is_leaf)
      ++common_words;

    for (int i = 0; i < 26; ++i) {
      if (child[i] && trie2->child[i])
        child[i]->_compare(trie2->child[i], common_words);
    }
  }

public:
  int count_words() {
    int count = 0;
    _count_words(count);
    return count;
  }
  int commons_words(Trie* trie2) {
    int count = 0;
    _compare(trie2, count);
    return count;
  }
};


/**
  This solution is O(L^2)
  We inserts L^2 strings to each trie O(L^2)
  then compare the L^2 strings in O(L^2)
  O(L^2 + L^2) = O(L^2)
*/
int common_substrings(string s1, string s2) {
  Trie trie1, trie2, *curr;
  for (int i = 0; i < s1.length(); ++i) {
    curr = &trie1;
    for (int j = i; j < s1.length(); ++j) {
      curr = curr->insert_char(s1[j]);
      curr->is_leaf = true;
    }
  }

  for (int i = 0; i < s2.length(); ++i) {
    curr = &trie2;
    for (int j = i; j < s2.length(); ++j) {
      curr = curr->insert_char(s2[j]);
      curr->is_leaf = true;
    }
  }
  return trie1.commons_words(&trie2);
}

int main() {
  string s1 = "aaaaa";
  string s2 = "aaaaa";
  cout << common_substrings(s1, s2) << endl;
  return 0;
}