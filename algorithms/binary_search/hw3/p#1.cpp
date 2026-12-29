#include <iostream>
#include <algorithm>
#include <vector>
#include <unordered_map>
using namespace std;

int missing(vector<int> nums, int idx) {
  return nums[idx] - nums[0] - idx;
}

int kth(vector<int> nums, int k, int idx) {
  return nums[idx] + k - missing(nums, idx);
}

int kth_in_sorted_array(vector<int> nums, int k) {
  int n = (int) nums.size();
  if (k > missing(nums, n - 1))
    return kth(nums, k, n - 1);
  int start = 0, end = n - 1, desired_idx = end;

  while (start <= end)
  {
    int mid = start + (end - start) / 2;
    if (missing(nums, mid) >= k)
      desired_idx = mid, end = mid - 1;
    else
      start = mid + 1;
  }
  return kth(nums, k, desired_idx - 1);
}


int main() {
  vector<int> nums = { 4, 7, 9, 10 };
  vector<int> try_k = { 1, 3 };

  cout << "First test case" << kth_in_sorted_array(nums, try_k[0]) << endl;
  cout << "Second test case" << kth_in_sorted_array(nums, try_k[1]) << endl;
  return 0;
}