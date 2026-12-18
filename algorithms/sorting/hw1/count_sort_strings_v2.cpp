#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;
// { "ziad", "belal", "adam", "baheir", "ali" }

/**
 * O(n + 26) = O(n), not adaptive, not online, stable
 */

void count_sort(vector<string>& strs, int idx) {
  if (strs.size() == 0)
    return;
  
  vector<vector<string>> freq(26);
  for (int i = 0; i < (int)strs.size(); i++)
    freq[strs[i][idx] - 'a'].push_back(strs[i]);
  
  if (idx == 0)
  {
      for (int i = 0; i < 26; i++)
        count_sort(freq[i], 1);
  }
  

  int j = 0;
  for (int i = 0; i < 26; i++)
  {
    for (int k = 0; k < (int)freq[i].size(); k++, j++)
      strs[j] = freq[i][k];
  }
}

void count_sort(vector<string>& strs) {
  count_sort(strs, 0);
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