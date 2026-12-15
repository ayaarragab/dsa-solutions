#include <bits/stdc++.h>
#include <vector>
using namespace std;

template <typename t> class TreeNode {
public:
  t val{};
  TreeNode<t> *left{};
  TreeNode<t> *right{};
  TreeNode<t>(t val) : val(val) {}
};

template <typename t> class BinaryTree {
public:
  TreeNode<t> *root{};
  string postfix_expression{};
  BinaryTree<t>(t root_val) { root = new TreeNode(root_val); }

  BinaryTree<t>(string postfix_expression)
      : postfix_expression(postfix_expression) {}

  BinaryTree<t>(TreeNode<t> *root)
      : root(root) {}

  void add(vector<t> values, vector<char> directions) {
    TreeNode<t> *current = this->root;
    for (t i = 0; i < values.size(); ++i) {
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
    stack<pair<TreeNode<t>*, bool>> call_stack_sim;
    vector<t> result;
    call_stack_sim.push({ root, false });
    while (!call_stack_sim.empty()) {
      pair<TreeNode<t>*, bool> curr_pair = call_stack_sim.top();
      call_stack_sim.pop();
      if (curr_pair.second) {
        result.push_back(curr_pair.first->val);
      } else {
        if (curr_pair.first->right)
          call_stack_sim.push({ curr_pair.first->right, false });
        call_stack_sim.push({ curr_pair.first, true });
        if (curr_pair.first->left)
          call_stack_sim.push({ curr_pair.first->left, false });
      }
    }
    return result;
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
    vector<t> vec = (new BinaryTree<t>(_build_from_postfix(expression)))->get_inorder_vec_iteratively();
    string infix = "";
    for (char c : vec) {
      infix += c;
    }
    return infix;
  }

  string serialize_canoncial(TreeNode<t>* root) {
    string repr = "";
    string lrepr;
    string rrepr;
    repr += "(" + to_string(root->val);
    if (root->left) {
      lrepr = "(" + serialize_canoncial(root->left) + ")";
    } else
      lrepr = "()";
    if (root->right) {
      rrepr = "(" + serialize_canoncial(root->right) + ")";
    } else
      rrepr = "()";
    if (lrepr < rrepr)
      repr += (lrepr + rrepr);
    else
      repr += (rrepr + lrepr);
    repr += ")";
    return repr;
  }

  string serialize(TreeNode<t>* root) {
    string repr = "";
    string lrepr;
    string rrepr;
    repr += "(" + to_string(root->val);
    if (root->left) {
      lrepr = "(" + serialize(root->left) + ")";
    } else
      lrepr = "()";
    if (root->right) {
      rrepr = "(" + serialize(root->right) + ")";
    } else
      rrepr = "()";
    repr += (lrepr + rrepr + ")"); 
    return repr;
  }

  static TreeNode<int>* build_from_preorder(const vector<int>& preorder, vector<int>::iterator start, vector<int>::iterator end, int &idx) {
    if (start == end || idx >= preorder.size())
      return nullptr;
    
    TreeNode<int>* root = new TreeNode<int>(preorder[idx]);
    
    auto split = start;
    
    bool witihin = false;

    for (auto it = start; it != end; ++it) {
      if (*it > preorder[idx]) {
        split = it;
        witihin = true;
        break;
      }
    }
    if (!witihin)
      split = end;

    ++idx;
    root->left = build_from_preorder(preorder, start + 1, split, idx);
    root->right = build_from_preorder(preorder, split, end, idx);
    return root;
  }
static void _insert_level_order(TreeNode<t>*& root, int val) {
    if (!root) {
        root = new TreeNode<t>(val);
        return;
    }

    TreeNode<t>* current = root;

    while (true) {
        if (val < current->val) {
            if (!current->left) {
                current->left = new TreeNode<t>(val);
                return;
            }

            current = current->left;
        }
        else if (val > current->val) {
            if (!current->right) {
                current->right = new TreeNode<t>(val);
                return;
            }

            current = current->right;
        }
        else {
            return; // Ignore duplicates
        }
    }
}

static TreeNode<t>* build_from_level_order(
    const vector<int>& level_order,
    TreeNode<t>*& root,
    int& abs_root_val
) {
    for (int index = 0; index < level_order.size(); ++index) {
        _insert_level_order(root, level_order[index]);

        if (index == 0)
            abs_root_val = level_order[index];
    }

    return root;
}
};

int main() {
  vector<int> level_order = { 50, 20, 60, 15, 45, 70, 35, 73 };
  int idx = 0;
  TreeNode<int>* node = nullptr;
  int abs_root_val = -1;
  TreeNode<int>* root = BinaryTree<int>::build_from_level_order(level_order, node, abs_root_val);
  BinaryTree<int> tree(root);
  tree.print_inorder();
  return 0;
}