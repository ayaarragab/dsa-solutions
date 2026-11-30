#include "BinaryTree.h"

void print_vector(vector<int> vec) {
  for (int i = 0; i < vec.size(); ++i) {
    cout << vec[i] << " ";
  }
  cout << endl;
}

int main() {
  BinaryTree<char> tree("23+4*");
  // 7 4 8 2 5 9 1 3 10 6

  TreeNode<char>* root = tree.build_from_postfix();
  cout << "Root is " << root->val << endl;
  BinaryTree<char>::print_postorder(root);
}
