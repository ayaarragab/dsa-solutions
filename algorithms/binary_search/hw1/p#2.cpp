#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;

// {{1,12},{2,9},{3,10},{13,14},{15,16},{16,17}}

class Solution
{
public:
  int lower_bound(const vector<vector<int>> &nums, int target)
  {
    int start = 0, end = nums.size() - 1;
    while (start < end)
    {
      int mid = start + (end - start) / 2;
      if (target > nums[mid][0])
        start = mid + 1;
      else
        end = mid;
    }
    if (start < 0 || start >= nums.size())
      return -1;
    return nums[start][0] >= target ? start : -1;
  }
  vector<int> findRightInterval(vector<vector<int>> &intervals)
  {
    int len = intervals.size();
    vector<vector<int>> startings;
    vector<int> res(len, -1);
    for (int i = 0; i < len; i++)
      startings.push_back({ intervals[i][0], i });
    sort(startings.begin(), startings.end());

    for (int i = 0; i < len; i++)
    {
      int idx = lower_bound(startings, intervals[i][1]);
      if (idx != -1)
        res[i] = startings[idx][1]; 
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