#include <iostream>
#include <algorithm>
#include <vector>
#include <unordered_map>
using namespace std;

int findKthNumber(int m, int n, int k)
{
  vector<int> nums;
  int counter = 0;
  for (int i = 1; i <= m; ++i)
  {
    for (int j = 1; j <= n; ++j)
    {
      nums.push_back(i * j);
      ++counter;
    }
  }
  sort(nums.begin(), nums.end());
  return nums[k - 1];
}

int main() {
  cout << findKthNumber(2, 3, 6) << endl;
  return 0;
}