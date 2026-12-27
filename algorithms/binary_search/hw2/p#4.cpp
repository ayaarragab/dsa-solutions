#include <iostream>
#include <algorithm>
#include <vector>
#include <unordered_map>
using namespace std;

class Solution
{
public:
  bool possible(vector<int> &houses, vector<int> &heaters, int r)
  {
    int covered_houses = 0;
    for (int &h : heaters)
    {
      int left = h - r;
      int right = h + r;

      while (covered_houses < (int)houses.size() && (houses[covered_houses] >= left && houses[covered_houses] <= right))
        ++covered_houses;
    }

    return covered_houses == (int)houses.size();
  }

  /**
  vector<int> houses = {1, 5};
  vector<int> heaters = {10};
   */

  int decide_max(vector<int> &houses, vector<int> &heaters)
  {
    int max_1 = *max_element(houses.begin(), houses.end());
    int max_2 = *max_element(heaters.begin(), heaters.end());
    return max_1 > max_2 ? max_1 : max_2;
  }
  int findRadius(vector<int> &houses, vector<int> &heaters)
  {
    int start = 0, end = decide_max(houses, heaters), min_distance = -1;

    while (start <= end)
    {
      int mid = start + (end - start) / 2;
      if (possible(houses, heaters, mid))
        end = mid - 1, min_distance = mid;
      else
        start = mid + 1;
    }
    return min_distance;
  }
};

int main()
{
  vector<int> houses = {282475249, 622650073, 984943658, 144108930, 470211272, 101027544, 457850878, 458777923};
  vector<int> heaters = {823564440, 115438165, 784484492, 74243042, 114807987, 137522503, 441282327, 16531729, 823378840, 143542612};

  Solution sol;

  cout << sol.findRadius(houses, heaters) << endl;
  return 0;
}