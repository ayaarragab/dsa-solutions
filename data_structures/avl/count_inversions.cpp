#include <bits/stdc++.h>
#include <vector>
using namespace std;

class AvlTree {
  struct TreeNode {
    TreeNode *left{};
    TreeNode *right{};
    int val{};
    int height{};
    int subtree_count{1};
    TreeNode(int val) : val(val) {};

    int get_height(TreeNode *node) { return node ? node->height : -1; }
    int get_subtree_count(TreeNode *node) { return node ? node->subtree_count : 0; }
    
    void update() {
      int left_h = get_height(left);
      int right_h = get_height(right);
      int left_c = get_subtree_count(left);
      int right_c = get_subtree_count(right);
      subtree_count = 1 + left_c + right_c;
      height = 1 + max(left_h, right_h);
    }

    int get_BF() { return get_height(left) - get_height(right); }
  };

  void _print_inorder(TreeNode *root) {
    if (!root)
      return;
    _print_inorder(root->left);
    cout << root->val << " ";
    _print_inorder(root->right);
  }

  void _print_preorder(TreeNode *root) {
    if (!root)
      return;
    cout << root->val << " ";
    _print_preorder(root->left);
    _print_preorder(root->right);
  }

  TreeNode *_insert(TreeNode *root, int val) {
    if (!root) {
      root = new TreeNode(val);
      return root;
    }
    if (val > root->val)
      root->right = _insert(root->right, val);

    if (val < root->val)
      root->left = _insert(root->left, val);

    root->update();
    return balance(root);
  }

  pair<bool, int> _lower_bound(TreeNode *root, int target) {
    if (!root)
      return {false, -1};

    if (root->val == target)
      return {true, root->val};

    pair<bool, int> l_search = _lower_bound(root->left, target);

    if (l_search.first)
      return l_search;

    if (root->val >= target)
      return {true, root->val};

    return _lower_bound(root->right, target);
  }

  pair<bool, int> _upper_bound(TreeNode *root, int target) {
    if (!root)
      return {false, -1};

    pair<bool, int> l_search = _upper_bound(root->left, target);

    if (l_search.first)
      return l_search;

    if (root->val > target)
      return {true, root->val};

    return _upper_bound(root->right, target);
  }

  int _get_current_inversions(TreeNode* root, int target) {
    if (!root)
      return 0;
    int sum = 0;
    if (target < root->val) {
      sum += 1;
      if (root->right)
        sum += root->right->subtree_count;
      if (root->left)
        sum += _get_current_inversions(root->left, target);
    } else if (target > root->val) {
      if (root->right)
        sum += _get_current_inversions(root->right, target);
    }
    return sum;
  }
  int _count_inversion(const vector<int> &vec) {
    int sum = 0;
    for (int target : vec) {
      sum += _get_current_inversions(root, target);
      insert(target);
    }
    return sum;
  }
public:
  TreeNode *root{};

  TreeNode *left_rotation(TreeNode *P) {
    TreeNode *Q = P->right;
    P->right = Q->left;
    Q->left = P;
    P->update();
    Q->update();
    return Q;
  }

  TreeNode *right_rotation(TreeNode *Q) {
    TreeNode *P = Q->left;
    Q->left = P->right;
    P->right = Q;
    Q->update();
    P->update();
    return P;
  }

  TreeNode *balance(TreeNode *root) {
    if (root->get_BF() == 2) {
      if (root->left->get_BF() == -1)
        root->left = left_rotation(root->left);
      root = right_rotation(root);
    } else if (root->get_BF() == -2) {
      if (root->right->get_BF() == 1)
        root->right = right_rotation(root->right);
      root = left_rotation(root);
    }
    return root;
  };

  TreeNode* insert(int val) { 
    root = _insert(root, val); 
    return root;
  }

  void print_inorder() {
    _print_inorder(root);
    cout << endl;
  }

  void print_preorder() {
    _print_preorder(root);
    cout << endl;
  }

  pair<bool, int> lower_bound(int target) { return _lower_bound(root, target); }
  pair<bool, int> upper_bound(int target) { return _upper_bound(root, target); }
  int count_inversion(const vector<int>& vec) {
    return _count_inversion(vec);
  }
};



int main() {
	AvlTree tree;

	vector<int> v { 10, 5, 8, 2, 12, 6 };
	//vector<int> v { 5, 4, 3, 2, 1};
	cout << tree.count_inversion(v);

	cout << "\nbye\n";

	return 0;
}
