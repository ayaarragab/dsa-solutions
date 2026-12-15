#include <bits/stdc++.h>
#include <vector>
using namespace std;

class AvlTree {
  struct TreeNode {
    TreeNode *left{};
    TreeNode *right{};
    int val{};
    int height{};
    TreeNode(int val) : val(val) {};

    int get_height(TreeNode *node) { return node ? node->height : -1; }

    void update_height() {
      int left_h = get_height(left);
      int right_h = get_height(right);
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

    root->update_height();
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

public:
  TreeNode *root{};

  TreeNode *left_rotation(TreeNode *P) {
    TreeNode *Q = P->right;
    P->right = Q->left;
    Q->left = P;
    Q->update_height();
    P->update_height();
    return Q;
  }

  TreeNode *right_rotation(TreeNode *Q) {
    TreeNode *P = Q->left;
    Q->left = P->right;
    P->right = Q;
    Q->update_height();
    P->update_height();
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

  void insert(int val) { root = _insert(root, val); }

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
};



int main() {
  AvlTree tree;
  vector<int> v = {2, 5, 13, 15, 20, 40, 50, 70};

  for (int i = 0; i < v.size(); ++i)
    tree.insert(v[i]);
  
  cout << "inorder: ";
  tree.print_inorder();

  cout << "preorder: ";
  tree.print_preorder();

  int upper_b = tree.lower_bound(15).second;

  cout << upper_b << endl;
}