#include <bits/stdc++.h>
using namespace std;

class AvlTree {
  struct TreeNode {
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

  TreeNode* left_rotation(TreeNode* P) {
    TreeNode* Q = P->right;
    P->right = Q->left;
    Q->left = P;
    Q->update_height();
    P->update_height();
    return Q;
  }

  TreeNode* right_rotation(TreeNode* Q) {
    TreeNode* P = Q->left;
    Q->left = P->right;
    P->right = Q;
    Q->update_height();
    P->update_height();
    return P;
  }

  TreeNode* balance(TreeNode* root) {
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

  TreeNode *insert(TreeNode *root, int val) {
    if (!root)
      return new TreeNode(val);

    if (val > root->val)
      root->right = insert(root->right, val);

    if (val < root->val)
      root->left = insert(root->left, val);
    
    root->update_height();
    return balance(root);
  }
  
};