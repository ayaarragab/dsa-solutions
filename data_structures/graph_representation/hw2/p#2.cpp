#include<iostream>
#include<algorithm>
#include<vector>
#include<unordered_map>
using namespace std;

struct edge {
  int from {}, to {}, weight {};
  edge(int from, int to, int weight) : from(from), to(to), weight(weight) {}
};

typedef vector<edge> GRAPH;

void add_edge(GRAPH &graph, int from, int to, int cost) {
	graph.push_back({from, to, cost});
}

void print_graph(GRAPH &graph) {
  for (int i = 0; i < (int) graph.size(); i++)
    cout << "[" << graph[i].from << "] -> [" << graph[i].to << "] with cost " << graph[i].weight << " USD" << endl; 
}

void print_graph(GRAPH &graph, unordered_map<int, string> mapper) {
  for (int i = 0; i < (int) graph.size(); i++)
    cout << "[" << mapper[graph[i].from] << "] -> [" << mapper[graph[i].to] << "] with cost " << graph[i].weight << " USD" << endl; 
}

struct IdMapper {
  unordered_map<string, int> string_to_int;
  unordered_map<int, string> int_to_String;
  int id { };

  int get_id(const string &s) {
    if (!string_to_int.count(s)) {
      string_to_int[s] = ++id;
      int_to_String[id] = s;
    }
    return string_to_int[s];
  }
  string get_string;
};

int main() {
  string city1 = "Cairo";
  string city2 = "California";
  IdMapper mapper;
  int id1 = mapper.get_id(city1);
  int id2 = mapper.get_id(city2);

  GRAPH g;
  add_edge(g, id1, id2, 100000);  
  print_graph(g, mapper.int_to_String);
  return 0;
}