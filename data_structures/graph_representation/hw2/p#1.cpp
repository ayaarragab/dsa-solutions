#include <iostream>
#include <algorithm>
#include <vector>
#include <map>
using namespace std;

struct edge {
  string city;
  int cost;

  bool operator < (const edge &e) const {
    if (city != e.city)
      return city < e.city;  
    return cost < e.cost;
  }
  edge(string city, int cost): city(city), cost(cost) {}
};

typedef map<string, vector<edge>> Graph;

void add_directed_edge(Graph &g, string from, string to, int cost) {
  g[from].push_back(edge(to, cost));
}

void print_list(Graph &g) {
  for (auto from : g)
  {
    sort(from.second.begin(), from.second.end());
    for (int i = 0; i < (int) from.second.size(); i++)
      cout << "There's a flight from " << from.first << " to " << from.second[i].city << " at cost " << from.second[i].cost << endl;
  }
}


int main() {
  Graph g;
  add_directed_edge(g, "Cairo", "Berlin", 12000);
  add_directed_edge(g, "Cairo", "California", 12000);
  add_directed_edge(g, "Cairo", "California", 1000);
  add_directed_edge(g, "Cairo", "San Francisco", 2000);
  add_directed_edge(g, "Hong Cong", "Cairo", 10000);
  add_directed_edge(g, "London", "Cairo", 30000);
  add_directed_edge(g, "Texas", "Cairo", 30000);

  print_list(g);
  return 0;
}