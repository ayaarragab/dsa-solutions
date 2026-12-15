#include "BinaryTree.h"

int main() {
	BinaryTree tree(1);
	tree.add( { 2 }, { 'L' });
	tree.add( { 3 }, { 'R' });
	// tree.add( { 2, 4, 8 }, { 'L', 'L', 'R' });
	// tree.add( { 2, 5, 9 }, { 'L', 'R', 'R' });
	// tree.add( { 3, 6, 10 }, { 'R', 'R', 'L' });
  tree.print_inorder();
  cout << tree.serialize(tree.root) << endl;
  cout << tree.serialize_canoncial(tree.root) << endl;
}
