#include <iostream>
#include <vector>
#include <algorithm>
#include <unordered_set>
using namespace std;

struct PairHash {
    size_t operator()(const pair<int, int>& p) const {
        return hash<int>()(p.first) ^ (hash<int>()(p.second) << 1);
    }
};

typedef vector<unordered_set<pair<int, int>, PairHash>> Graph;

void add_edge(Graph &graph, int from, int to, int cost) {
  graph[from].insert({ to, cost });
}

void print_adjacency_matrix(Graph &graph) {
  for (int i = 0; i < (int) graph.size(); i++) {
    for (auto it = graph[i].begin(); it != graph[i].end(); ++it)
      cout << "[" << i << "] -> [" << (*it).first << "] with cost (" << (*it).second << ")" << endl;
  }
}


int main() {
  Graph g(7);
  add_edge(g, 0, 1, 5);
  add_edge(g, 1, 2, 4); 
  add_edge(g, 2, 5, 3);
  add_edge(g, 6, 2, 3);
  add_edge(g, 3, 4, 10);
  add_edge(g, 5, 4, 12);
  add_edge(g, 1, 3, 2);
  add_edge(g, 2, 2, 1);
  add_edge(g, 6, 1, 4);
  add_edge(g, 3, 3, 6);
  add_edge(g, 5, 2, 5);

  print_adjacency_matrix(g);
  return 0;
}