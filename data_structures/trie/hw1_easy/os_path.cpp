#include <bits/stdc++.h>
using namespace std;

class Trie {
private:
  map<string, Trie*> child;
  bool is_leaf { };

public:
  void insert(vector<string> s, int idx = 0) {
    if (idx == s.size()) {
      is_leaf = true;
      return;
    }
    if (!child[s[idx]])
      child[s[idx]] = new Trie();
    child[s[idx]]->insert(s, idx + 1);
  }

  bool subpath_exist(const vector<string>& s, int idx = 0) {
    if (idx == s.size())
      return true;
    if (!child[s[idx]])
      return false;
    return child[s[idx]]->subpath_exist(s, idx + 1);
  }
};

int main() {
	Trie tree;

	vector<string> path;

	path = {"home", "software", "eclipse"};
	tree.insert(path);

	path = {"home", "software", "eclipse", "bin"};
	tree.insert(path);

	path = {"home", "installed", "gnu"};
	tree.insert(path);

	path = {"user", "mostafa", "tmp"};
	tree.insert(path);

	path = {"user", "mostafa", "tmp"};
	cout << tree.subpath_exist(path) << "\n"; // 1

	path = {"user", "mostafa"};
	cout << tree.subpath_exist(path) << "\n"; // 1

	path = {"user", "mostafa", "private"};
	cout << tree.subpath_exist(path) << "\n"; // 0

	return 0;
}
