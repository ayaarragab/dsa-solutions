#include<iostream>
#include<algorithm>
#include<vector>
#include<unordered_map>
using namespace std;

void print_neighbors(int** arr, int i, int j, int r, int c) {
  cout << "Node " << arr[i][j] << " Neighbors are: ";
  bool prev_exists = false;
  if (j - 1 >= 0) {
    cout << arr[i][j - 1];
    prev_exists = true;
  }

  if (j + 1 < c) {
    if (prev_exists)
      cout << ", ";
    cout << arr[i][j + 1];
    prev_exists = true;
  }

  if (i + 1 < r) {
    if (prev_exists)
      cout << ", ";
    cout << arr[i + 1][j];
    prev_exists = true;
  }
  if (i - 1 >= 0) {
    if (prev_exists)
      cout << ", ";
    cout << arr[i - 1][j];
  }
  cout << endl;
}

struct graph {
  int** matrix { };
  int r {}, c {};
  graph(int r, int c): r(r), c(c) {
    int k = 0;
    matrix = new int*[r];
    for (int i = 0; i < r; i++) {
      matrix[i] = new int[c];
      for (int j = 0; j < c; j++)
        matrix[i][j] = k++;
    }
  }
  void print() {
    for (int i = 0; i < r; i++)
    {
      for (int j = 0; j < c; j++)
        print_neighbors(matrix, i, j, r, c);
    }
  }
};

int main() {
  graph g(3, 4);
  g.print();
}