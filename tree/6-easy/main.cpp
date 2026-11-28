#include "BinaryTree.h"

int main() {
BinaryTree tree(1);

tree.add({2}, {'L'});
tree.add({3}, {'R'});

tree.add({2, 4}, {'L', 'L'});
tree.add({2, 5}, {'L', 'R'});

tree.add({3, 6}, {'R', 'L'});
tree.add({3, 7}, {'R', 'R'});
	// 7 4 8 2 5 9 1 3 10 6

  cout << tree.is_perfect() << endl;
}
