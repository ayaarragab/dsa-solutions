#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;

// { -1,0,5,5,9,12 }

int find_first(vector<int> &nums, int target, int start, int end)
{
  if (start > end)
    return -1;
  if(start == end)
    return nums[start] == target ? start : -1;
  int mid = start + (end - start) / 2;

  int num = nums[mid];

  if (target > num)
    return find_first(nums, target, mid + 1, end);
  else if (target < num)
    return find_first(nums, target, start, mid - 1);
  else
    return find_first(nums, target, start, mid);
  return start;
}
int find_last(vector<int> &nums, int target, int start, int end)
{
  if (start > end)
    return -1;

  if(start == end)
    return nums[start] == target ? start : -1;

  int mid = start + (end - start + 1) / 2;

  int num = nums[mid];

  if (target > num)
    return find_last(nums, target, mid + 1, end);
  else if (target < num)
    return find_last(nums, target, start, mid - 1);
  else
    return find_last(nums, target, mid, end);
  return start;
}
vector<int> searchRange(vector<int> &nums, int target)
{
  return {find_first(nums, target, 0, nums.size() - 1), find_last(nums, target, 0, nums.size() - 1)};
}

int main() {
  vector<int> vec = { -1,0,5,5,9,12 };
  vector<int> idx = searchRange(vec, 5);
  cout << idx[0] << "," << idx[1] << endl;
  return 0;
}