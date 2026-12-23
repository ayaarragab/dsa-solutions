#include <iostream>
#include <algorithm>
#include <vector>
#include <unordered_map>
using namespace std;

class Solution
{
public:
  bool isValidTriangle(int a, int b, int c)
  {
    return a > 0 && b > 0 && c > 0 &&
           a + b > c &&
           a + c > b &&
           b + c > a;
  }
  int triangleNumber(vector<int> &nums)
  {
    int len = (int)nums.size();
    if (len < 2)
      return 0;
    int count = 0;
    for (int i = 0; i < len; ++i)
    {
      for (int j = i + 1; j < len; ++j)
      {
        for (int k = j + 1; k < len; ++k)
        {
          if (isValidTriangle(nums[i], nums[j], nums[k]))
            ++count;
        }
      }
    }
    return count;
  }
};