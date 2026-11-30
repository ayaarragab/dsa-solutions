#pragma once
#include <bits/stdc++.h>
#include <climits>
#include <vector>
using namespace std;

class TreeNode {
public:
  int val{};
  TreeNode *left{};
  TreeNode *right{};
  TreeNode(int val) : val(val) {}
};

class BinaryTree {
public:
  TreeNode *root{};
  BinaryTree(int root_val) { root = new TreeNode(root_val); }

  void add(vector<int> values, vector<char> directions) {
    TreeNode *current = this->root;
    for (int i = 0; i < values.size(); ++i) {
      if (directions[i] == 'L') {
        if (!current->left)
          current->left = new TreeNode(values[i]);
        else
          assert(current->left->val == values[i]);
        current = current->left;
      } else {
        if (!current->right)
          current->right = new TreeNode(values[i]);
        else
          assert(current->right->val == values[i]);
        current = current->right;
      }
    }
  }

private:
  void _print_inorder(TreeNode *current) {
    if (!current)
      return;
    _print_inorder(current->left);
    cout << current->val << " ";
    _print_inorder(current->right);
  }
  bool _is_leaf(TreeNode *node) { return !node->left && !node->right; }
  int _max_in_tree(TreeNode *root) {
    if (!root)
      return 0;

    int res = root->val;
    if (root->left)
      res = max(res, _max_in_tree(root->left));
    if (root->right)
      res = max(res, _max_in_tree(root->right));
    return res;
  }
  int _max_depth(TreeNode *root) {
    if (!root)
      return 0;
    return 1 + max(_max_depth(root->left), _max_depth(root->right));
  }
  bool _have_path_sum_eq_target(TreeNode *root, int targetSum,
                                int currentSum = 0) {
    if (!root)
      return false;
    if (_is_leaf(root))
      return currentSum == targetSum;
    currentSum += root->val;
    return _have_path_sum_eq_target(root->left, targetSum, currentSum) ||
           _have_path_sum_eq_target(root->right, targetSum, currentSum);
  }
  bool _is_perfect(TreeNode *root, int height) {
    if (!root)
      return false;
    if (_is_leaf(root))
      return height == 1;
    return _is_perfect(root->left, height - 1) &&
           _is_perfect(root->right, height - 1);
  }

  vector<int> _left_tree_boundary(TreeNode* root) {
    vector<int> left_boundary_nodes;
    queue<TreeNode*> nodes_queue;
    nodes_queue.push(root);
    while (!nodes_queue.empty()) {
      int sz = nodes_queue.size();
      bool firstTime = true;
      while (sz--) {
        TreeNode* curr = nodes_queue.front();
        nodes_queue.pop();
        if (firstTime){
          left_boundary_nodes.push_back(curr->val);
          firstTime = !firstTime;
        }
        if (curr->left)
          nodes_queue.push(curr->left);
        if (curr->right)
          nodes_queue.push(curr->right);
        
      }
    }
    return left_boundary_nodes;
  }

public:
  void print_inorder() {
    _print_inorder(root);
    cout << endl;
  }

  int max_in_tree() { return _max_in_tree(root); }

  int max_depth() { return _max_depth(root); }

  bool have_path_sum_eq_target(int targetSum) {
    return _have_path_sum_eq_target(root, targetSum);
  }

  bool is_perfect() { return _is_perfect(root, max_depth()); }

  vector<int> left_tree_boundary() {
    return _left_tree_boundary(root);
  }
};