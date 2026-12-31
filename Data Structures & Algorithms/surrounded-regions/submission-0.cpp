class Solution {
public:
    void solve(vector<vector<char>>& board) {
        int n = board.size();
        int m = board[0].size();
        queue<pair<int,int>> q;

        for(int i=0; i<n; i++){
            for(int j=0; j<m; j++){
                if(i == 0 || j == 0 || i == n-1 || j == m-1){
                    if(board[i][j] == 'O'){
                        q.push({i,j});
                        board[i][j] = '-';
                    }
                }
            }
        }
        vector<pair<int,int>> dirs = {{1,0},{0,1},{-1,0},{0,-1}};
        while(!q.empty()){
            auto [r,c] = q.front();
            q.pop();

            for(auto d: dirs){
                int nr = r + d.first;
                int nc = c + d.second;
                if(nr >=0 && nc >= 0 && nr < n && nc < m && board[nr][nc] == 'O'){
                    q.push({nr,nc});
                    board[nr][nc] = '-';
                }
            }
        }

        for(int i=0; i<n; i++){
            for(int j=0; j<m; j++){
                if(board[i][j] == '-'){
                    board[i][j] = 'O';
                }
                else{
                    board[i][j] = 'X';
                }
            }
        }
    }
};
