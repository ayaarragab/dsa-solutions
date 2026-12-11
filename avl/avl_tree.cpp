#include <bits/stdc++.h>
using namespace std;

class AvlTree {
  class TreeNode {
  public:
    TreeNode *left{};
    TreeNode *right{};
    int val{};
    int height{};
    TreeNode(int val) : val(val) {};

    int get_height(TreeNode* node) {
      return node ? node->height : -1;
    }

    void update_height() {
      int left_h = get_height(left);
      int right_h = get_height(right);
      height = 1 + max(left_h, right_h);
    }

    int get_BF() {
      return get_height(left) - get_height(right);
    }

  };

public:
  TreeNode *root;

  void balance(TreeNode *root) {};

  TreeNode *insert(TreeNode *root, int val) {
    if (!root)
      return new TreeNode(val);

    if (val > root->val)
      root->right = insert(root->right, val);

    if (val < root->val)
      root->left = insert(root->left, val);

    return root;
  }
};