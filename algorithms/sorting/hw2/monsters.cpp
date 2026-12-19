#include <iostream>
#include <algorithm>
#include <vector>
#include <climits>
using namespace std;

bool monster_reached(vector<int> &dist, int start)
{
  for (int i = start; i < (int)dist.size(); ++i)
  {
    if (dist[i] <= 0 && dist[i] != INT_MIN)
      return true;
  }
  return false;
}
int eliminateMaximum(vector<int> &dist, vector<int> &speed)
{
  sort(dist.begin(), dist.end());
  int m = 0;
  int i = 1;
  int m_idx = 0;
  while (!monster_reached(dist, i) && m_idx < dist.size())
  {
    ++m;
    for (; i < (int)dist.size(); ++i)
      dist[i] -= speed[i];
    dist[m_idx] = INT_MIN;
    i = ++m_idx;
  }
  return m;
}

int main() {
  vector<int> monsters = {1,3,4};
  vector<int> speeds = {1,1,1};
  cout << eliminateMaximum(monsters, speeds) << endl;
  return 0;
}