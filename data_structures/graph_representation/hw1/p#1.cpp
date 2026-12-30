#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;

struct edge {
  int cost {};
  int to {};
};

typedef vector<edge> GRAPH;

bool compare_costs(edge &e1, edge &e2) {
  return e1.cost < e2.cost;
}

void add_edge(GRAPH &graph, int from, int to, int cost) {
  graph[from].cost = cost;
  graph[from].to = to;
}

void print_adjacency_matrix(GRAPH &graph) {
  sort(graph.begin(), graph.end(), compare_costs);
  for (int i = 0; i < (int) graph.size(); i++)
    cout << "[" << i << "] -> [" << graph[i].to << "] with cost (" << graph[i].cost << ")" << endl;
}

int main() {
  GRAPH g(6);
  add_edge(g, 0, 1, 2);
  add_edge(g, 1, 2, 3);
  add_edge(g, 2, 5, 1);
  add_edge(g, 6, 2, 1);
  add_edge(g, 3, 4, 10);
  add_edge(g, 5, 4, 10);
  print_adjacency_matrix(g);
  return 0;
}