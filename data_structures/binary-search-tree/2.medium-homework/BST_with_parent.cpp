#include <bits/stdc++.h>
#include <cstddef>
#include <vector>
using namespace std;

template <typename t> class TreeNode {
public:
  t val{};
  TreeNode<t> *left{};
  TreeNode<t> *right{};
  TreeNode<t> *parent{};
  TreeNode<t>(t val) : val(val) {}
};

template <typename t> class BinaryTree {
public:
  TreeNode<t> *root{};
  string postfix_expression{};
  BinaryTree<t>(t root_val) { root = new TreeNode(root_val); }

  BinaryTree<t>(string postfix_expression)
      : postfix_expression(postfix_expression) {}

  BinaryTree<t>(TreeNode<t> *root) : root(root) {}

  void add(vector<t> values, vector<char> directions) {
    TreeNode<t> *current = this->root;
    for (t i = 0; i < values.size(); ++i) {
      if (directions[i] == 'L') {
        if (!current->left) {
          TreeNode<int> *newNode = new TreeNode(values[i]);
          current->left = newNode;
          newNode->parent = current;
        }
        else
          assert(current->left->val == values[i]);
        current = current->left;
      } else {
        if (!current->right) {
          TreeNode<int> *newNode = new TreeNode(values[i]);
          current->right = newNode;
          newNode->parent = current;
        }
        else
          assert(current->right->val == values[i]);
        current = current->right;
      }
    }
  }

private:
  void _print_inorder(TreeNode<t> *current) {
    if (!current)
      return;
    _print_inorder(current->left);
    cout << current->val << " ";
    _print_inorder(current->right);
  }

  bool _is_leaf(TreeNode<t> *node) { return !node->left && !node->right; }
  t _max_in_tree(TreeNode<t> *root) {
    if (!root)
      return 0;

    t res = root->val;
    if (root->left)
      res = max(res, _max_in_tree(root->left));
    if (root->right)
      res = max(res, _max_in_tree(root->right));
    return res;
  }
  t _max_depth(TreeNode<t> *root) {
    if (!root)
      return 0;
    return 1 + max(_max_depth(root->left), _max_depth(root->right));
  }
  bool _have_path_sum_eq_target(TreeNode<t> *root, t targetSum,
                                t currentSum = 0) {
    if (!root)
      return false;
    if (_is_leaf(root))
      return currentSum == targetSum;
    currentSum += root->val;
    return _have_path_sum_eq_target(root->left, targetSum, currentSum) ||
           _have_path_sum_eq_target(root->right, targetSum, currentSum);
  }
  bool _is_perfect(TreeNode<t> *root, t height) {
    if (!root)
      return false;
    if (_is_leaf(root))
      return height == 1;
    return _is_perfect(root->left, height - 1) &&
           _is_perfect(root->right, height - 1);
  }

  vector<t> _left_tree_boundary(TreeNode<t> *root) {
    vector<t> left_boundary_nodes;
    queue<TreeNode<t> *> nodes_queue;
    nodes_queue.push(root);
    while (!nodes_queue.empty()) {
      t sz = nodes_queue.size();
      bool firstTime = true;
      while (sz--) {
        TreeNode<t> *curr = nodes_queue.front();
        nodes_queue.pop();
        if (firstTime) {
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

  static TreeNode<char> *_build_from_postfix(string expression) {
    stack<TreeNode<char> *> expression_stk;
    TreeNode<char> *root;
    for (char c : expression) {
      TreeNode<char> *node = new TreeNode<char>(c);
      if (isdigit(c)) {
        expression_stk.push(node);
      } else {
        TreeNode<char> *op_right = expression_stk.top();
        expression_stk.pop();
        TreeNode<char> *op_left = expression_stk.top();
        expression_stk.pop();
        node->left = op_left;
        node->right = op_right;
        expression_stk.push(node);
        root = node;
      }
    }
    return root;
  }

  static void _print_postorder(TreeNode<t> *root) {
    TreeNode<t> *current = root;
    if (!current)
      return;
    _print_postorder(current->left);
    _print_postorder(current->right);
    cout << current->val;
  }

  vector<t> _get_inorder_vec_iteratively(TreeNode<t> *root) {
    stack<pair<TreeNode<t> *, bool>> call_stack_sim;
    vector<t> result;
    call_stack_sim.push({root, false});
    while (!call_stack_sim.empty()) {
      pair<TreeNode<t> *, bool> curr_pair = call_stack_sim.top();
      call_stack_sim.pop();
      if (curr_pair.second) {
        result.push_back(curr_pair.first->val);
      } else {
        if (curr_pair.first->right)
          call_stack_sim.push({curr_pair.first->right, false});
        call_stack_sim.push({curr_pair.first, true});
        if (curr_pair.first->left)
          call_stack_sim.push({curr_pair.first->left, false});
      }
    }
    return result;
  }

  TreeNode<t> *min_node(TreeNode<t> *cur) {
    while (cur && cur->left)
      cur = cur->left;
    return cur;
  }

public:
  void print_inorder() {
    _print_inorder(root);
    cout << endl;
  }

  static void print_postorder(TreeNode<t> *root) {
    _print_postorder(root);
    cout << endl;
  }

  t max_in_tree() { return _max_in_tree(root); }

  t max_depth() { return _max_depth(root); }

  bool have_path_sum_eq_target(t targetSum) {
    return _have_path_sum_eq_target(root, targetSum);
  }

  bool is_perfect() { return _is_perfect(root, max_depth()); }

  vector<t> left_tree_boundary() { return _left_tree_boundary(root); }

  static TreeNode<char> *build_from_postfix(string postfix_expression) {
    return _build_from_postfix(postfix_expression);
  }

  vector<t> get_inorder_vec_iteratively() {
    return _get_inorder_vec_iteratively(root);
  }

  static string from_postfix_to_infix(string expression) {
    vector<t> vec = (new BinaryTree<t>(_build_from_postfix(expression)))
                        ->get_inorder_vec_iteratively();
    string infix = "";
    for (char c : vec) {
      infix += c;
    }
    return infix;
  }

  TreeNode<t> *deleteNode(TreeNode<t> *root, int key) {
    if (!root)
      return nullptr;
    else if (root->val > key)
      root->left = deleteNode(root->left, key);
    else if (root->val < key)
      root->right = deleteNode(root->right, key);
    else {
      TreeNode<t> *temp = root;
      if (!root->left && !root->right)
        return nullptr;
      else if (!root->right)
        root = root->left;
      else if (!root->left)
        root = root->right;
      else {
        TreeNode<t> *successor = min_node(root->right);
        root->val = successor->val;
        root->right = deleteNode(root->right, root->val);
        temp = nullptr;
      }
      if (temp)
        delete temp;
    }
    return root;
  }

  void insert_node(TreeNode<t> *root, int val) {
    if (!root)
      root = new TreeNode<t>(val);
    if (val < root->val) {
      if (!root->left) {
        TreeNode<t> *new_node = new TreeNode<t>(val);
        root->left = new_node;
        new_node->parent = root;
      }
      else
        insert_node(root->left, val);
    } else if (val < root->val) {
      if (!root->right) {
        TreeNode<t> *new_node = new TreeNode<t>(val);
        root->right = new_node;
        new_node->parent = root;
      }
      else
        insert_node(root->right, val);
    }
  }

  TreeNode<t> *searchBST(TreeNode<t> *root, int val) {
    TreeNode<t> *curr = root;
    while (curr) {
      if (curr->val == val)
        return curr;
      else if (val < curr->val)
        curr = curr->left;
      else
        curr = curr->right;
    }
    return nullptr;
  }
  bool isLeaf(TreeNode<t> *root) {
    return (!root->left && !root->right);
  }
  
  TreeNode<t> *successor(int val) {
    TreeNode<t> *targetNode = searchBST(root, val);
    if (!targetNode)
      return nullptr;
    
    if(targetNode->right) {
      if (isLeaf(targetNode->right)) {
        return targetNode->right;
      } else
        return min_node(targetNode->right);
    }

    TreeNode<t> *parent = targetNode->parent;
    
    while (parent && parent->right == targetNode) {
      targetNode = parent, parent = parent->parent;
    }
    if (parent)
      return parent;
    return nullptr;
  }

  void successor_queries(TreeNode<t>* root, vector<vector<int>>& queries, int &prev) {
    if(!root)
      return;
    successor_queries(root->left, queries, prev);
    
    if (prev != -1)
      queries.push_back({ prev, root->val });
    
    prev = root->val;
    
    successor_queries(root->right, queries, prev);
  }
  vector<vector<int>> successor_queries() {
    int prev = -1;
    vector<vector<int>> sucessors;
    successor_queries(root, sucessors, prev);
    return sucessors;
  }
};



template <typename t> void print_vector(vector<t> vec) {
  for (int i = 0; i < vec.size(); ++i) {
    cout << vec[i] << " ";
  }
  cout << endl;
}

template <typename t> void print_vectors(vector<vector<t>>& vec) {
  for (vector<t>& v : vec)
    print_vector(v);
}

int main() {
  BinaryTree<int> tree(20);
  tree.add({ 15, 12 }, { 'L', 'L' });
  tree.add({ 15, 17 }, { 'L', 'R' });
  tree.add({ 30, 40 }, { 'R', 'R' });
  tree.add({ 30, 17 }, { 'R', 'L' });

  vector<vector<int>> vec = tree.successor_queries();
  print_vectors(vec);
  
  return 0;
}