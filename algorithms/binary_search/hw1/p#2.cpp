#include <iostream>
#include <algorithm>
#include <vector>
#include <unordered_map>
using namespace std;

// {{1,12},{2,9},{3,10},{13,14},{15,16},{16,17}}

class Solution
{
public:
  vector<int> findRightInterval(vector<vector<int>> &intervals)
  {
    int len = intervals.size();
    vector<int> startings;
    unordered_map<int, int> h_map;
    vector<int> res(len, -1);
    for (int i = 0; i < len; i++) {
        startings.push_back(intervals[i][0]);
        h_map[intervals[i][0]] = i;
    }
    
    sort(startings.begin(), startings.end());

    for (int i = 0; i < len; i++)
    {
      auto val = lower_bound(startings.begin(), startings.end(), intervals[i][1]);
      if (val != startings.end())
        res[i] = h_map[*val]; 
    }
    return res;
  }
};

int main() {
  vector<vector<int>> intervals = {{1,12},{2,9},{3,10},{13,14},{15,16},{16,17}};
  Solution sol;
  vector<int> res = sol.findRightInterval(intervals);
  for (int i = 0; i < res.size(); i++)
    cout << res[i] << endl;
  
  return 0;
}