#include <bits/stdc++.h>
using namespace std;

class TreeNode {
  public:
  TreeNode* left {};
  TreeNode* right {};
  int val {};
  int height {};
  TreeNode(int val): val(val) {};
};

class AvlTree {
  public:

  void update_height() {
    
  }
  
  void balance(TreeNode* root) {};

  TreeNode* insert(TreeNode* root, int val) {
    if (!root)
      return nullptr;
    
    TreeNode* new_node = new TreeNode(val);
    if (val > root->val)
      root->right = insert(root->right, val);
    if (val < root->val)
      root->left = insert(root->left, val);
    
    balance(root);
    
    return new_node;
  }
};