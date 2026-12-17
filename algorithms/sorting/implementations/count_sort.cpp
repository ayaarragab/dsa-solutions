#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;
//{ 9, 2, 10, 0, 5, 3, 90, 85 };

/**
 * O(n + max), not adaptive, not online, not stable
 */

void count_sort(vector<int>& nums) {
  int max_e = *max_element(nums.begin(), nums.end());
  vector<int> freq(max_e + 1);
  for (int i = 0; i < (int)nums.size(); i++)
    ++freq[nums[i]];
  int j = 0;
  for (int i = 0; i <= max_e; i++)
  {
    for (int k = 0; k < freq[i]; k++, j++)
      nums[j] = i;
  }
}

void print(const vector<int>& nums) {
  for (const int &num : nums)
    cout << num << ", ";
  cout << endl;
}

int main() {
  vector<int> nums = { 9, 2, 10, 0, 5, 3, 90, 85 };
  count_sort(nums);
  print(nums);
  return 0;
}