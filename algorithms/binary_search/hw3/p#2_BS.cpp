#include <iostream>
#include <algorithm>
#include <vector>
#include <unordered_map>
using namespace std;

int less_than_num(int m, int n, int num) {
  int cnt = 0;
  for (int r = 1; r <= m; r++)
    cnt += min(num / r, n);
  return cnt;
}

int findKthNumber(int m, int n, int k)
{
  int start = 1, end = n * m, desired = end;

  while (start <= end)
  {
    int mid = start + (end - start) / 2;
    if (less_than_num(m, n, mid) < k)
      start = mid + 1;
    else
      desired = mid, end = mid - 1;
  }
  return desired;
}

int main() {
  cout << findKthNumber(2, 3, 6) << endl;
  return 0;
}