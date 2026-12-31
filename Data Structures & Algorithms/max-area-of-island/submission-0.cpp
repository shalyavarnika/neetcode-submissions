class Solution {
public:
    vector<vector<int>> dir = {{1,0},{0,1},{-1,0},{0,-1}};
    void calcMaxArea(int i, int j, vector<vector<int>>& grid, int n, int m, int& currMaxArea){
        currMaxArea++;
        grid[i][j] = -1;
        for(auto d: dir){
            int nr = i+d[0];
            int nc = j+d[1];
            if(nr >= 0 && nc >= 0 && nr < n && nc < m && grid[nr][nc] == 1){
                calcMaxArea(nr,nc,grid,n,m,currMaxArea);
            }
        }
    }
    int maxAreaOfIsland(vector<vector<int>>& grid) {
        int n = grid.size();
        int m = grid[0].size();
        int maxArea = 0;
        for(int i=0; i<n; i++){
            for(int j=0; j<m; j++){
                if(grid[i][j] == 1){
                    int currMaxArea = 0;
                    calcMaxArea(i,j,grid,n,m,currMaxArea);
                    maxArea = max(maxArea, currMaxArea);
                }
            }
        }
        return maxArea;
    }
};
