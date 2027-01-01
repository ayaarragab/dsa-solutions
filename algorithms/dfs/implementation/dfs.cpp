#include<iostream>
#include<algorithm>
#include<vector>
using namespace std;

typedef vector<vector<int>> graph;

void add_directed_edge(graph &g, int from, int to) {
  g[from].push_back(to);
}

void dfs(const graph &g, vector<bool> &visited, int current = 0) {
  cout << current << " ";
  visited[current] = true;
  
  for (const int i : g[current])
  {
    if (!visited[i])
      dfs(g, visited, i);
  }
}

int main() {
  graph g(6);

  vector<bool> visited(6);

  add_directed_edge(g, 0, 1);
  add_directed_edge(g, 1, 2);
  add_directed_edge(g, 0, 3);
  add_directed_edge(g, 3, 5);
  add_directed_edge(g, 5, 4);
  add_directed_edge(g, 2, 0);

  dfs(g, visited);
  cout << endl;
  return 0;
}