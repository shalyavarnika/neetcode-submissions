class Solution {
public:
    void subsetsHelper(vector<int>& nums, int i, int n, vector<vector<int>>& ans, vector<int>& currSubset){
        if(i == n){
            ans.push_back(currSubset);
            return;
        }

        subsetsHelper(nums,i+1,n,ans,currSubset);
        currSubset.push_back(nums[i]);
        subsetsHelper(nums,i+1,n,ans,currSubset);
        currSubset.pop_back();
    }
    vector<vector<int>> subsets(vector<int>& nums) {

        vector<vector<int>> ans;
        int n = nums.size();
        vector<int> currSubset;
        subsetsHelper(nums,0,n,ans,currSubset);
        return ans;
    }
};