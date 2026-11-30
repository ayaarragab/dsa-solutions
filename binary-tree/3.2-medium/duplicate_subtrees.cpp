#include "BinaryTree.h"

/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    void serialize_and_get_subtrees_vector(TreeNode<int>* root, vector<string>& subtrees) {
        string repr = "(" + to_string(root->val);
        string lrepr = "()";
        string rrepr = "()";

        if(root->left)
            serialize_and_get_subtrees_vector(root->left, subtrees);
        if(root->right)
            serialize_and_get_subtrees_vector(root->right, subtrees);
        repr += (lrepr + rrepr + ")");
        if(lrepr != "()" || rrepr != "()")
            subtrees.push_back(repr);
    }
    vector<string> findDuplicateSubtrees(TreeNode<int>* root) {
        vector<string> subtrees;
        if(!root)
            return subtrees;
        sort(subtrees.begin(), subtrees.end());
        vector<string> result;
        serialize_and_get_subtrees_vector(root, subtrees);
        int j;
        for(int i = 0; i < subtrees.size();) {
            j = i + 1;
            while(j < subtrees.size() && subtrees[i] == subtrees[j])
                ++j;
            if(j > i + 1)
                result.push_back(subtrees[i]);
            i = j;
        }
        return result;
    }
};