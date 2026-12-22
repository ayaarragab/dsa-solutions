#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;


int binary_search(vector<int> &nums, int val, int start, int end)
{
  if (start > end)
    return -1;
  // { -1,0,3,5,9,12 }
  int mid = start + (end - start) / 2;
  int num = nums[mid];
  if (val > num)
    return binary_search(nums, val, mid + 1, end);
  else if (val < num)
    return binary_search(nums, val, start, mid - 1);
  return mid;
}
int search(vector<int> &nums, int target)
{
  return binary_search(nums, target, 0, nums.size() - 1);
}

int main() {
  vector<int> vec = { -1,0,3,5,9,12 };
  int idx = search(vec, 5);
  cout << idx << endl;
  return 0;
}