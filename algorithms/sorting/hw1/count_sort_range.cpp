#include <iostream>
#include <vector>
#include <climits>
using namespace std;

template <typename t> void push_or_increment(vector<t> &freq, bool negative)
{
  if (negative)
    ++freq[1];
  else
    ++freq[0];
}

template <typename t> int max_val(vector<t> &nums)
{
  int val = INT_MIN;
  for (t &num : nums)
  {
    if (abs(num) > val)
      val = abs(num);
  }
  return val;
}

template <typename t> void fill_with_vector_zeros(vector<vector<t>> &freq) {
  for (int i = 0; i < freq.size(); i++)
    freq[i] = { 0, 0 };
}

template <typename t> vector<t> count_sort(vector<t> &nums)
{
  int max_num = max_val(nums);
  vector<vector<t>> freq(max_num + 1);
  
  fill_with_vector_zeros(freq);

  for (int i = 0; i < (int)nums.size(); ++i)
    push_or_increment(freq[abs(nums[i])], nums[i] < 0);
  
  int j = 0;
  for (int k = max_num; k >= 0; --k)
  {
    int sz = freq[k][1];
    while (sz--)
    {
      nums[j] = -k;
      ++j;
    }
  }

  for (int k = 0; k <= max_num; ++k)
  {
    int sz = freq[k][0];
    while (sz--)
    {
      nums[j] = k;
      ++j;
    }
  }
  return nums;
}

template <typename t> void print(const vector<t>& nums) {
  for (const t &num : nums)
    cout << num << ", ";
  cout << endl;
}

void count_sort_range(vector<long long>& nums) {
  int max_num = max_val(nums);
  int prefix = max_num - (max_num % 1000);
  for (int i = 0; i < (int)nums.size(); i++)
    nums[i] -= prefix;
  count_sort(nums);
  for (int i = 0; i < (int)nums.size(); i++)
      nums[i] += prefix;
}

int main() {
  vector<long long> nums = { 10000107, 10000035, 10000001 };
  count_sort_range(nums);
  print(nums);
  return 0;
}