class Solution {
public:
    void islandsAndTreasure(vector<vector<int>>& grid) {
        int n = grid.size();
        int m = grid[0].size();
        queue<vector<int>> q;
        for(int i=0; i<n; i++){
            for(int j=0; j<m; j++){
                if(grid[i][j] == 0){
                    q.push({i,j});
                }
            }
        }
        vector<vector<int>> dir = {{0,-1},{-1,0},{1,0},{0,1}};
        while(!q.empty()){
            auto tp = q.front();
            q.pop();

            for(auto d: dir){
                int r = tp[0] + d[0];
                int c = tp[1] + d[1];

                if(r >= 0 && c >= 0 && r < n && c < m && grid[r][c] > grid[tp[0]][tp[1]]+1){
                    grid[r][c] = grid[tp[0]][tp[1]]+1;
                    q.push({r,c});
                }
            }
        }
    }
};
