#include<iostream>
#include<algorithm>
#include<vector>
#include<unordered_map>
using namespace std;

typedef vector<vector<int>> graph;

void add_directed_edge(graph &g, int from, int to) {
  g[from].push_back(to);
}

void print_2_len_paths(graph &g) {
  for (int i = 0; i < g.size(); i++)
  {
    int one = i;
    for (int j = 0; j < (int) g[i].size(); j++)
    {
      int two = g[i][j];
      for (int k = 0; k < g[two].size(); k++)
        cout << one << two << g[two][k] << endl;
    }
  }
}

int main() {
	int nodes, edges;
	cin >> nodes >> edges;

	graph graph(nodes);	// observe: empty lists

	for (int e = 0; e < edges; ++e) {
		int from, to;
		cin >> from >> to;
		add_directed_edge(graph, from, to);
	}
	print_2_len_paths(graph);
	return 0;
}