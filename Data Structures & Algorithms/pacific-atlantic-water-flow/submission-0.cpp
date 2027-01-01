// needs <vector>, <utility>
class Solution {
    int n, m;                            // number of rows and columns
    vector<vector<pair<int,int>>> vis;   // per cell: first = Pacific, second = Atlantic

    // Search inward from an ocean, marking every cell whose water can reach it.
    // ocean: 0 = Pacific, 1 = Atlantic
    void dfs(int r, int c, int ocean, vector<vector<int>>& h) {
        // Reference to this cell's flag for the current ocean
        int& seen = (ocean == 0) ? vis[r][c].first : vis[r][c].second;

        if (seen) return;                // already explored for this ocean
        seen = 1;                        // this cell can reach the ocean

        // down, up, right, left
        static const int dirs[4][2] = {{1,0},{-1,0},{0,1},{0,-1}};

        for (const auto& d : dirs) {
            int nr = r + d[0], nc = c + d[1];   // neighbour's position

            // We're walking backwards from the ocean, so go level or uphill:
            // water can then flow from the neighbour down to this cell.
            if (nr >= 0 && nc >= 0 && nr < n && nc < m &&
                h[nr][nc] >= h[r][c]) {
                dfs(nr, nc, ocean, h);
            }
        }
    }

public:
    vector<vector<int>> pacificAtlantic(vector<vector<int>>& heights) {
        n = heights.size();
        m = heights[0].size();
        vis.assign(n, vector<pair<int,int>>(m, {0, 0}));   // nothing reached yet

        // Start from the left and right edges
        for (int i = 0; i < n; i++) {
            dfs(i, 0, 0, heights);        // left: Pacific
            dfs(i, m - 1, 1, heights);    // right: Atlantic
        }
        // Start from the top and bottom edges
        for (int j = 0; j < m; j++) {
            dfs(0, j, 0, heights);        // top: Pacific
            dfs(n - 1, j, 1, heights);    // bottom: Atlantic
        }

        // Keep the cells that can reach both oceans
        vector<vector<int>> res;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (vis[i][j].first && vis[i][j].second) {
                    res.push_back({i, j});
                }
            }
        }
        return res;
    }
};

// Time:  O(n * m), each cell is expanded at most once per ocean
// Space: O(n * m), for the flag grid and the recursion stack