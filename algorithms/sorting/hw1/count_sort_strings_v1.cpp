#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;
// { "ziad", "belal", "adam", "baheir", "ali" }

/**
 * O(n + 26) = O(n), not adaptive, not online, stable
 */

void count_sort(vector<string>& strs) {
  vector<vector<string>> freq(26);
  for (int i = 0; i < (int)strs.size(); i++)
    freq[strs[i][0] - 'a'].push_back(strs[i]);
  
  int j = 0;
  for (int i = 0; i < 26; i++)
  {
    for (int k = 0; k < (int)freq[i].size(); k++, j++)
      strs[j] = freq[i][k];
  }
}

void print(const vector<string>& strs) {
  for (const string &s : strs)
    cout << s << ", ";
  cout << endl;
}

int main() {
  vector<string> strs = { "ziad", "belal", "adam", "baheir", "ali" };
  count_sort(strs);
  print(strs);
  return 0;
}