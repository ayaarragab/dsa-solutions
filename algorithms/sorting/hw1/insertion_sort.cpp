#include <iostream>
#include <vector>
using namespace std;
//{ 9, 2, 10, 0, 5, 3, 90, 85 };
void insertion_sort(vector<int>& array) {
  int j = 0;
  for(int i = 1; i < (int) array.size(); ++i) {
    int key = array[i], k = i;
    while (j >= 0 && array[j] < key)
    {
      swap(array[j], array[k]);
      k = j;
      --j;
    }
    j = i;
  }
}

void print(const vector<int>& nums) {
  for (const int &num : nums)
    cout << num << ", ";
  cout << endl;
}

int main() {
  vector<int> nums = { 9, 2, 10, 0, 5, 3, 90, 85 };
  insertion_sort(nums);
  print(nums);
  return 0;
}