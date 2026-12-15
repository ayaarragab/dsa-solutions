#include "BinaryTree.h"

class Solution {
public:

    // MODIFIED: We only need the leftmost node, not a pair.
    TreeNode<int>* getMinInPath(TreeNode<int>* root) {
        if (!root)
            return nullptr;

        while (root->left)
            root = root->left;

        return root;
    }

    // MODIFIED: Returns true only if the key was found.
    bool get_ancestors(TreeNode<int>* root, int key,
                       vector<TreeNode<int>*>& ancestors) {

        if (!root)
            return false;

        ancestors.push_back(root);

        if (root->val == key)
            return true;

        TreeNode<int>* next;

        if (key < root->val)
            next = root->left;
        else
            next = root->right;

        if (get_ancestors(next, key, ancestors))
            return true;

        // MODIFIED: Remove nodes that are not on the successful path.
        ancestors.pop_back();

        return false;
    }

    TreeNode<int>* _deleteNode(TreeNode<int>* root, int key,
                          vector<TreeNode<int>*>& ancestors) {

        // MODIFIED: Key was not found.
        if (ancestors.empty())
            return root;

        TreeNode<int>* target = ancestors.back();

        // MODIFIED: Parent might not exist if target is the root.
        TreeNode<int>* parent = nullptr;

        if (ancestors.size() >= 2)
            parent = ancestors[ancestors.size() - 2];

        TreeNode<int>* replacement = nullptr;

        // CASE 1: Node has two children.
        if (target->left && target->right) {

            TreeNode<int>* successor = getMinInPath(target->right);

            // MODIFIED:
            // Find the successor's parent to detach it correctly.
            if (successor != target->right) {

                TreeNode<int>* successorParent = target->right;

                while (successorParent->left != successor)
                    successorParent = successorParent->left;

                // Replace successor with its right child.
                successorParent->left = successor->right;

                // Attach the original right subtree to successor.
                successor->right = target->right;
            }

            // Attach the original left subtree to successor.
            successor->left = target->left;

            replacement = successor;
        }

        // CASE 2: Node has only one child.
        else if (target->left) {
            replacement = target->left;
        }
        else if (target->right) {
            replacement = target->right;
        }

        // CASE 3: Node is a leaf.
        // replacement remains nullptr.

        // MODIFIED:
        // Reconnect the parent to the replacement.
        // This also handles deleting the root.
        if (!parent) {
            root = replacement;
        }
        else if (parent->left == target) {
            parent->left = replacement;
        }
        else {
            parent->right = replacement;
        }

        // MODIFIED: Detach target before deleting it.
        target->left = nullptr;
        target->right = nullptr;

        delete target;

        return root;
    }

    TreeNode<int>* deleteNode(TreeNode<int>* root, int key) {

        if (!root)
            return nullptr;

        vector<TreeNode<int>*> ancestors;

        // MODIFIED: Check whether the key actually exists.
        if (!get_ancestors(root, key, ancestors))
            return root;

        return _deleteNode(root, key, ancestors);
    }
};