#include "BinaryTree.h"

template <typename t> void print_vector(vector<t> vec) {
  for (int i = 0; i < vec.size(); ++i) {
    cout << vec[i] << " ";
  }
  cout << endl;
}

int main() {
  cout << BinaryTree<char>::from_postfix_to_infix("23+4*") << endl;
  return 0;
}
