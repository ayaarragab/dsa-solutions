#include <iostream>
#include <vector>
#include <climits>
using namespace std;

void push_or_increment(vector<int> &freq, bool negative)
{
  if (negative)
    ++freq[1];
  else
    ++freq[0];
}
int max_val(vector<int> &nums)
{
  int val = INT_MIN;
  for (int &num : nums)
  {
    if (abs(num) > val)
      val = abs(num);
  }
  return val;
}

void fill_with_vector_zeros(vector<vector<int>> &freq) {
  for (int i = 0; i < freq.size(); i++)
    freq[i] = { 0, 0 };
}

vector<int> sortArray(vector<int> &nums)
{
  int max_num = max_val(nums);
  vector<vector<int>> freq(max_num + 1);
  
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

void print(const vector<int>& nums) {
  for (const int &num : nums)
    cout << num << ", ";
  cout << endl;
}

int main() {
  vector<int> nums = { 0, -2, 5, 0, 5, -3, -1 };
  sortArray(nums);
  print(nums);
  return 0;
}