#include <iostream>
#include <vector>
#include <algorithm>
#include <unordered_set>
using namespace std;

typedef vector<unordered_set<int>> Graph;

void add_edge(Graph &graph, int from, int to) {
  graph[from].insert(to);
}

void print_adjacency_matrix(Graph &graph) {
  for (int i = 0; i < (int) graph.size(); i++) {
    for (auto it = graph[i].begin(); it != graph[i].end(); ++it)
      cout << "[" << i << "] -> [" << (*it) << "]\n";
  }
}


int main() {
  Graph g(7);
  add_edge(g, 0, 1);
  add_edge(g, 1, 2);
  add_edge(g, 2, 5);
  add_edge(g, 6, 2);
  add_edge(g, 3, 4);
  add_edge(g, 5, 4);
  add_edge(g, 1, 3);
  add_edge(g, 2, 2);
  add_edge(g, 6, 1);
  add_edge(g, 3, 3);
  add_edge(g, 5, 2);
  print_adjacency_matrix(g);
  return 0;
}