#include "BinaryTree.h"

int main() {
	BinaryTree tree(1);
	tree.add( { 2, 4, 7 }, { 'L', 'L', 'L' });
	tree.add( { 2, 4, 8 }, { 'L', 'L', 'R' });
	tree.add( { 2, 5, 9 }, { 'L', 'R', 'R' });
	tree.add( { 3, 6, 10 }, { 'R', 'R', 'L' });

	tree.print_inorder();
	// 7 4 8 2 5 9 1 3 10 6

  cout << tree.max_depth() << endl;

  BinaryTree tree2(1);

  tree2.add({2}, {'L'});
  tree2.add({3}, {'R'});
  tree2.add({4}, {'L', 'L'});
  tree2.add({5}, {'L', 'R'});
  tree2.add({6}, {'R', 'L'});
  tree2.add({7}, {'R', 'R'});

// Expected Maximum Depth: 3
  cout << tree2.max_depth() << endl;
	return 0;
}
