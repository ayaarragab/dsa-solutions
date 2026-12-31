#include<iostream>
#include<algorithm>
#include<vector>
#include<unordered_map>
using namespace std;

typedef vector<vector<int>> graph;

void add_directed_edge(graph &g, int from, int to) {
  g[from].push_back(to);
}

void print_chain(graph &g, int from) {
  cout << from << endl;
  if (!(int)g[from].size())
    return;
  
  print_chain(g, g[from][0]);
}

int main() {
    int nodes = 5;
    int edges = 4;

    graph g(nodes);

    add_directed_edge(g, 0, 1);
    add_directed_edge(g, 1, 2);
    add_directed_edge(g, 2, 3);
    add_directed_edge(g, 3, 4);

    int queries[] = {0, 2, 4};

    for (int node : queries) {
        print_chain(g, node);
        cout << '\n';
    }

    return 0;
}