#include <iostream>
#include <algorithm>
#include <vector>
#include <climits>
using namespace std;

typedef vector<vector<int>> graph;

void add_undirected_edge(graph &g, int from, int to) {
  g[from].push_back(to);
  g[to].push_back(from);
}

graph build_from_edge_list(int n, vector<vector<int>> &edges) {
  graph g(n);

  for (vector<int> &edge : edges)
    add_undirected_edge(g, edge[0], edge[1]);
  
  return g;
}

void dfs(graph &g, int node, vector<bool> &visited) {
  visited[node] = true;
  
  for (int i = 0; i < (int)g[node].size(); i++) {
    if (!visited[g[node][i]])
      dfs(g, g[node][i], visited);
    
  }
  
}

int count_connected_components(int n, vector<vector<int>> &edges) {
  graph g = build_from_edge_list(n, edges);
  vector<bool> visited(n);
  int count = 0;
  for (int i = 0; i < (int) g.size(); i++)
  {
    if (!visited[i])
    {
      count += 1;
      dfs(g, i, visited);
    }
  }
  return count;
}

int main() {
  vector<vector<int>> edges = { { 0, 1 }, { 1, 2 } ,{ 3, 4 } };
  cout << count_connected_components(5, edges) << endl;
  return 0;
}