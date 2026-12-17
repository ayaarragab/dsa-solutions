#include <iostream>
#include <vector>
using namespace std;
//{ 9, 2, 10, 0, 5, 3, 90, 85 };
void insertion_sort(vector<int>& array) {
  for(int i = 1; i < (int) array.size(); ++i) {
    int j = i - 1, key = array[i];
    bool changed = false;
    for (; j >= 0; --j)
    {
      if (array[j] > key) {
        array[j + 1] = array[j];
        changed = true;
      } else
        break;
    }
    if (changed)
      array[j + 1] = key;
    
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