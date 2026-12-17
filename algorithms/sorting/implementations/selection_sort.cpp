#include <iostream>
#include <vector>
#include <climits>

using namespace std;
//{ 9, 2, 10, 0, 5, 3, 90, 85 };

/**
 * O(n^2), not adaptive, not online, not stable
 */

int get_min_idx(const vector<int>& nums, int start) {
  pair<int, int> min_val_idx = { INT_MAX, -1 };

  for (int i = start; i < nums.size(); i++)
  {
    if (nums[i] < min_val_idx.first)
    {
      min_val_idx.first = nums[i];
      min_val_idx.second = i;
    }
  }
  return min_val_idx.second;
}

void selection_sort(vector<int>& nums) {
  for (int i = 0; i < (int) nums.size(); i++)
  {
    int min_idx = get_min_idx(nums, i);
    swap(nums[min_idx], nums[i]);
  }
}

void print(const vector<int>& nums) {
  for (const int &num : nums)
    cout << num << ", ";
  cout << endl;
}

int main() {
  vector<int> nums = { 9, 2, 10, 0, 5, 3, 90, 85 };
  selection_sort(nums);
  print(nums);
  return 0;
}