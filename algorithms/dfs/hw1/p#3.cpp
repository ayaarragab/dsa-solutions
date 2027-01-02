#include <iostream>
#include <algorithm>
#include <vector>
#include <climits>
using namespace std;



int count_cc(int n, vector<vector<int>> &edges) {
  if (!edges.size())
    return 0;
  
  int count = 1;

  int from = edges[0][1];

  for (int i = 1; i < (int) edges.size(); i++)
  {
    if (from != edges[i][0])
      count += 1;
    from = edges[i][1];
  }
  return count; 
}

int main() {
  vector<vector<int>> edges = { { 0, 1 }, { 1, 2 }, { 2, 3 } ,{ 3, 4 } };
  cout << count_cc(5, edges) << endl;
  return 0;
}