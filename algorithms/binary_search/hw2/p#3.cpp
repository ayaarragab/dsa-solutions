#include <iostream>
#include <algorithm>
#include <vector>
#include <unordered_map>
using namespace std;


bool isValidTriangle(int a, int b, int c)
{
  return a + b > c;
}
int triangleNumber(vector<int> &nums)
{
  int len = (int)nums.size();
  if (len < 2)
    return 0;
  // { 4,2,3,4 }
  int count = 0;
  sort(nums.begin(), nums.end());
  for (int i = 0; i < len; ++i)
  {
    for (int j = i + 1; j < len; ++j)
    {
      int start = j + 1, first_invalid_idx = len, end = len - 1;
      while (start <= end)
      {
        int mid = start + (end - start) / 2;
        if (isValidTriangle(nums[i], nums[j], nums[mid]))
          start = mid + 1;
        else
          end = mid - 1, first_invalid_idx = mid;
      }
      count += first_invalid_idx - (j + 1);
    }
  }
  return count;
}

int main() {
  vector<int> nums = { 4,2,3,4 };  
  cout << triangleNumber(nums) << endl;
  return 0;
}