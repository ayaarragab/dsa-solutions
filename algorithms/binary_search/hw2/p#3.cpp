#include <iostream>
#include <algorithm>
#include <vector>
#include <unordered_map>
using namespace std;

bool possible(vector<int> &bloomDay, int m, int k, int days)
{
  int bouquets = 0, flowers = 0;
  int cnt = 0;
  for (int i = 0; i < (int)bloomDay.size() && cnt <= days; ++i)
  {
    if (days >= bloomDay[i])
    {
      ++flowers;
      if (flowers >= k)
        ++bouquets, flowers = 0;
      if (bouquets == m)
        return true;
      if (bloomDay[i] > 1)
        ++cnt;
      
    } else  
      flowers = 0;
  }
  return false;
}
int minDays(vector<int> &bloomDay, int m, int k)
{
  int start = 1, end = *max_element(bloomDay.begin(), bloomDay.end()), days = -1;
  while (start <= end)
  {
    int mid = start + (end - start) / 2;
    if (possible(bloomDay, m, k, mid))
      end = mid - 1, days = mid;
    else
      start = mid + 1;
  }
  return days;
}

int main()
{
  vector<int> nums = {1,1,1,1};
  cout << minDays(nums, 3, 1) << endl;
}