WEEK_NUM = 9
WEEK_THEME = "Graphs, BFS, DFS & Union-Find"

DAYS = {
    1: [
        ("LC0323_ConnectedComponentsGraph.java", "LC0323 Number of Connected Components in an Undirected Graph", """/**
 * Problem: 323. Number of Connected Components in an Undirected Graph
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Disjoint Set Union decrementing component count per successful union of distinct roots.
 *
 * Time Complexity: O(E * alphaN)
 * Space Complexity: O(N)
 */
public class LC0323_ConnectedComponentsGraph {
    private int[] parent;

    public int countComponents(int n, int[][] edges) {
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int count = n;
        for (int[] e : edges) {
            int ra = find(e[0]), rb = find(e[1]);
            if (ra != rb) { parent[ra] = rb; count--; }
        }
        return count;
    }

    private int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }

    public static void main(String[] args) {
        LC0323_ConnectedComponentsGraph sol = new LC0323_ConnectedComponentsGraph();
        System.out.println(sol.countComponents(5, new int[][]{{0,1},{1,2},{3,4}})); // 2
    }
}
"""),
        ("LC0332_ReconstructItinerary.java", "LC0332 Reconstruct Itinerary", """import java.util.*;

/**
 * Problem: 332. Reconstruct Itinerary
 * Difficulty: Hard
 * Category: Depth-First Search, Graph, Eulerian Circuit
 *
 * Algorithm:
 * Hierholzer's Eulerian path DFS consuming lexicographically smallest outgoing edges via PriorityQueue.
 *
 * Time Complexity: O(E log E)
 * Space Complexity: O(V + E)
 */
public class LC0332_ReconstructItinerary {
    public List<String> findItinerary(List<List<String>> tickets) {
        Map<String, PriorityQueue<String>> graph = new HashMap<>();
        for (List<String> t : tickets) graph.computeIfAbsent(t.get(0), k -> new PriorityQueue<>()).offer(t.get(1));
        LinkedList<String> route = new LinkedList<>();
        dfs("JFK", graph, route);
        return route;
    }

    private void dfs(String u, Map<String, PriorityQueue<String>> g, LinkedList<String> route) {
        PriorityQueue<String> pq = g.get(u);
        while (pq != null && !pq.isEmpty()) dfs(pq.poll(), g, route);
        route.addFirst(u);
    }

    public static void main(String[] args) {
        LC0332_ReconstructItinerary sol = new LC0332_ReconstructItinerary();
        System.out.println(sol.findItinerary(Arrays.asList(Arrays.asList("JFK","SFO"), Arrays.asList("SFO","ATL"))));
    }
}
"""),
        ("LC0417_PacificAtlanticWaterFlow.java", "LC0417 Pacific Atlantic Water Flow", """import java.util.*;

/**
 * Problem: 417. Pacific Atlantic Water Flow
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Reverse uphill DFS from Pacific and Atlantic borders; collect coordinates reachable from both oceans.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0417_PacificAtlanticWaterFlow {
    public List<List<Integer>> pacificAtlantic(int[][] heights) {
        int m = heights.length, n = heights[0].length;
        boolean[][] pac = new boolean[m][n], atl = new boolean[m][n];
        for (int r = 0; r < m; r++) { dfs(heights, pac, r, 0, -1); dfs(heights, atl, r, n - 1, -1); }
        for (int c = 0; c < n; c++) { dfs(heights, pac, 0, c, -1); dfs(heights, atl, m - 1, c, -1); }
        List<List<Integer>> res = new ArrayList<>();
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++)
                if (pac[r][c] && atl[r][c]) res.add(Arrays.asList(r, c));
        return res;
    }

    private void dfs(int[][] h, boolean[][] vis, int r, int c, int prev) {
        if (r < 0 || r >= h.length || c < 0 || c >= h[0].length || vis[r][c] || h[r][c] < prev) return;
        vis[r][c] = true;
        dfs(h, vis, r + 1, c, h[r][c]); dfs(h, vis, r - 1, c, h[r][c]);
        dfs(h, vis, r, c + 1, h[r][c]); dfs(h, vis, r, c - 1, h[r][c]);
    }

    public static void main(String[] args) {
        LC0417_PacificAtlanticWaterFlow sol = new LC0417_PacificAtlanticWaterFlow();
        System.out.println(sol.pacificAtlantic(new int[][]{{1,2,2},{3,2,3},{2,4,5}}));
    }
}
"""),
        ("LC0433_MinimumGeneticMutation.java", "LC0433 Minimum Genetic Mutation", """import java.util.*;

/**
 * Problem: 433. Minimum Genetic Mutation
 * Difficulty: Medium
 * Category: Hash Table, String, Breadth-First Search
 *
 * Algorithm:
 * Shortest-path BFS mutating each of 8 gene positions over A/C/G/T against a HashSet bank.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0433_MinimumGeneticMutation {
    public int minMutation(String startGene, String endGene, String[] bank) {
        Set<String> valid = new HashSet<>(Arrays.asList(bank));
        if (!valid.contains(endGene)) return -1;
        Queue<String> q = new LinkedList<>();
        q.offer(startGene);
        char[] bases = {'A', 'C', 'G', 'T'};
        int steps = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                String cur = q.poll();
                if (cur.equals(endGene)) return steps;
                char[] arr = cur.toCharArray();
                for (int j = 0; j < 8; j++) {
                    char orig = arr[j];
                    for (char b : bases) {
                        arr[j] = b;
                        String next = new String(arr);
                        if (valid.remove(next)) q.offer(next);
                    }
                    arr[j] = orig;
                }
            }
            steps++;
        }
        return -1;
    }

    public static void main(String[] args) {
        LC0433_MinimumGeneticMutation sol = new LC0433_MinimumGeneticMutation();
        System.out.println(sol.minMutation("AACCGGTT", "AACCGGTA", new String[]{"AACCGGTA"})); // 1
    }
}
"""),
        ("LC0463_IslandPerimeter.java", "LC0463 Island Perimeter", """/**
 * Problem: 463. Island Perimeter
 * Difficulty: Easy
 * Category: Array, Depth-First Search, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Add 4 per land cell and subtract 2 for each shared top or left adjacent land neighbor.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(1)
 */
public class LC0463_IslandPerimeter {
    public int islandPerimeter(int[][] grid) {
        int p = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 1) {
                    p += 4;
                    if (r > 0 && grid[r - 1][c] == 1) p -= 2;
                    if (c > 0 && grid[r][c - 1] == 1) p -= 2;
                }
            }
        }
        return p;
    }

    public static void main(String[] args) {
        LC0463_IslandPerimeter sol = new LC0463_IslandPerimeter();
        System.out.println(sol.islandPerimeter(new int[][]{{0,1,0,0},{1,1,1,0},{0,1,0,0},{1,1,0,0}})); // 16
    }
}
"""),
        ("LC0542_ZeroOneMatrix.java", "LC0542 01 Matrix", """import java.util.*;

/**
 * Problem: 542. 01 Matrix
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Multi-source BFS seeding all zero cells simultaneously and relaxing unvisited 1-cells outward.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0542_ZeroOneMatrix {
    public int[][] updateMatrix(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        Queue<int[]> q = new LinkedList<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (mat[r][c] == 0) q.offer(new int[]{r, c});
                else mat[r][c] = -1;
            }
        }
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            for (int[] d : dirs) {
                int nr = cur[0] + d[0], nc = cur[1] + d[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && mat[nr][nc] == -1) {
                    mat[nr][nc] = mat[cur[0]][cur[1]] + 1;
                    q.offer(new int[]{nr, nc});
                }
            }
        }
        return mat;
    }

    public static void main(String[] args) {
        LC0542_ZeroOneMatrix sol = new LC0542_ZeroOneMatrix();
        System.out.println(Arrays.deepToString(sol.updateMatrix(new int[][]{{0,0,0},{0,1,0},{1,1,1}})));
    }
}
""")
    ],
    2: [
        ("LC0695_MaxAreaOfIsland.java", "LC0695 Max Area of Island", """/**
 * Problem: 695. Max Area of Island
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Union Find, Matrix
 *
 * Algorithm:
 * Sink visited land cells to 0 via DFS flood fill while summing component cell count.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0695_MaxAreaOfIsland {
    public int maxAreaOfIsland(int[][] grid) {
        int best = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 1) best = Math.max(best, dfs(grid, r, c));
            }
        }
        return best;
    }

    private int dfs(int[][] g, int r, int c) {
        if (r < 0 || r >= g.length || c < 0 || c >= g[0].length || g[r][c] == 0) return 0;
        g[r][c] = 0;
        return 1 + dfs(g, r + 1, c) + dfs(g, r - 1, c) + dfs(g, r, c + 1) + dfs(g, r, c - 1);
    }

    public static void main(String[] args) {
        LC0695_MaxAreaOfIsland sol = new LC0695_MaxAreaOfIsland();
        System.out.println(sol.maxAreaOfIsland(new int[][]{{1,1,0},{1,0,0},{0,0,1}})); // 3
    }
}
"""),
        ("LC0721_AccountsMerge.java", "LC0721 Accounts Merge", """import java.util.*;

/**
 * Problem: 721. Accounts Merge
 * Difficulty: Medium
 * Category: Array, Hash Table, String, Depth-First Search, Union Find
 *
 * Algorithm:
 * Union-Find connects account indices sharing any email, then groups and sorts emails per root account.
 *
 * Time Complexity: O(N * K log NK)
 * Space Complexity: O(N * K)
 */
public class LC0721_AccountsMerge {
    public List<List<String>> accountsMerge(List<List<String>> accounts) {
        int n = accounts.size();
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        Map<String, Integer> emailToId = new HashMap<>();
        for (int i = 0; i < n; i++) {
            for (int j = 1; j < accounts.get(i).size(); j++) {
                String email = accounts.get(i).get(j);
                Integer owner = emailToId.putIfAbsent(email, i);
                if (owner != null) parent[find(parent, i)] = find(parent, owner);
            }
        }
        Map<Integer, TreeSet<String>> groups = new HashMap<>();
        for (Map.Entry<String, Integer> e : emailToId.entrySet()) {
            int root = find(parent, e.getValue());
            groups.computeIfAbsent(root, k -> new TreeSet<>()).add(e.getKey());
        }
        List<List<String>> res = new ArrayList<>();
        for (Map.Entry<Integer, TreeSet<String>> g : groups.entrySet()) {
            List<String> merged = new ArrayList<>();
            merged.add(accounts.get(g.getKey()).get(0));
            merged.addAll(g.getValue());
            res.add(merged);
        }
        return res;
    }

    private int find(int[] p, int x) { return p[x] == x ? x : (p[x] = find(p, p[x])); }

    public static void main(String[] args) {
        LC0721_AccountsMerge sol = new LC0721_AccountsMerge();
        System.out.println(sol.accountsMerge(Arrays.asList(Arrays.asList("John","a@b.com"), Arrays.asList("John","a@b.com","c@d.com"))));
    }
}
"""),
        ("LC0733_FloodFill.java", "LC0733 Flood Fill", """import java.util.*;

/**
 * Problem: 733. Flood Fill
 * Difficulty: Easy
 * Category: Array, Depth-First Search, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Connected 4-directional DFS painting matching original source color with target color when color != target.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0733_FloodFill {
    public int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int orig = image[sr][sc];
        if (orig != color) dfs(image, sr, sc, orig, color);
        return image;
    }

    private void dfs(int[][] img, int r, int c, int orig, int color) {
        if (r < 0 || r >= img.length || c < 0 || c >= img[0].length || img[r][c] != orig) return;
        img[r][c] = color;
        dfs(img, r + 1, c, orig, color); dfs(img, r - 1, c, orig, color);
        dfs(img, r, c + 1, orig, color); dfs(img, r, c - 1, orig, color);
    }

    public static void main(String[] args) {
        LC0733_FloodFill sol = new LC0733_FloodFill();
        System.out.println(Arrays.deepToString(sol.floodFill(new int[][]{{1,1,1},{1,1,0},{1,0,1}}, 1, 1, 2)));
    }
}
"""),
        ("LC0752_OpenTheLock.java", "LC0752 Open the Lock", """import java.util.*;

/**
 * Problem: 752. Open the Lock
 * Difficulty: Medium
 * Category: Array, Hash Table, String, Breadth-First Search
 *
 * Algorithm:
 * Shortest-path BFS over 4-wheel state space skipping deadends and visited lock states.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0752_OpenTheLock {
    public int openLock(String[] deadends, String target) {
        Set<String> blocked = new HashSet<>(Arrays.asList(deadends));
        if (blocked.contains("0000")) return -1;
        Queue<String> q = new LinkedList<>();
        q.offer("0000"); blocked.add("0000");
        int turns = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                String cur = q.poll();
                if (cur.equals(target)) return turns;
                char[] arr = cur.toCharArray();
                for (int w = 0; w < 4; w++) {
                    char orig = arr[w];
                    for (int delta : new int[]{-1, 1}) {
                        arr[w] = (char) ('0' + (orig - '0' + delta + 10) % 10);
                        String next = new String(arr);
                        if (blocked.add(next)) q.offer(next);
                    }
                    arr[w] = orig;
                }
            }
            turns++;
        }
        return -1;
    }

    public static void main(String[] args) {
        LC0752_OpenTheLock sol = new LC0752_OpenTheLock();
        System.out.println(sol.openLock(new String[]{"8888"}, "0009")); // 1
    }
}
"""),
        ("LC0785_IsGraphBipartite.java", "LC0785 Is Graph Bipartite?", """import java.util.*;

/**
 * Problem: 785. Is Graph Bipartite?
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * 2-color BFS across each uncolored connected component rejecting adjacent nodes with identical color.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V)
 */
public class LC0785_IsGraphBipartite {
    public boolean isBipartite(int[][] graph) {
        int n = graph.length;
        int[] color = new int[n];
        for (int i = 0; i < n; i++) {
            if (color[i] != 0) continue;
            Queue<Integer> q = new LinkedList<>();
            q.offer(i); color[i] = 1;
            while (!q.isEmpty()) {
                int u = q.poll();
                for (int v : graph[u]) {
                    if (color[v] == 0) { color[v] = -color[u]; q.offer(v); }
                    else if (color[v] == color[u]) return false;
                }
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0785_IsGraphBipartite sol = new LC0785_IsGraphBipartite();
        System.out.println(sol.isBipartite(new int[][]{{1,3},{0,2},{1,3},{0,2}})); // true
    }
}
"""),
        ("LC0797_AllPathsFromSourceToTarget.java", "LC0797 All Paths From Source to Target", """import java.util.*;

/**
 * Problem: 797. All Paths From Source to Target
 * Difficulty: Medium
 * Category: Backtracking, Depth-First Search, Breadth-First Search, Graph
 *
 * Algorithm:
 * DAG DFS backtracking from vertex 0 enumerating every path terminating at vertex n - 1.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC0797_AllPathsFromSourceToTarget {
    public List<List<Integer>> allPathsSourceTarget(int[][] graph) {
        List<List<Integer>> res = new ArrayList<>();
        List<Integer> path = new ArrayList<>();
        path.add(0);
        dfs(graph, 0, path, res);
        return res;
    }

    private void dfs(int[][] g, int u, List<Integer> path, List<List<Integer>> res) {
        if (u == g.length - 1) { res.add(new ArrayList<>(path)); return; }
        for (int v : g[u]) {
            path.add(v);
            dfs(g, v, path, res);
            path.remove(path.size() - 1);
        }
    }

    public static void main(String[] args) {
        LC0797_AllPathsFromSourceToTarget sol = new LC0797_AllPathsFromSourceToTarget();
        System.out.println(sol.allPathsSourceTarget(new int[][]{{1,2},{3},{3},{}})); // [[0,1,3],[0,2,3]]
    }
}
""")
    ],
    3: [
        ("LC0802_FindEventualSafeStates.java", "LC0802 Find Eventual Safe States", """import java.util.*;

/**
 * Problem: 802. Find Eventual Safe States
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Graph, Topological Sort
 *
 * Algorithm:
 * Three-state DFS (0 unvisited, 1 visiting, 2 safe) flagging nodes free of directed cycle reachability.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V)
 */
public class LC0802_FindEventualSafeStates {
    public List<Integer> eventualSafeNodes(int[][] graph) {
        int n = graph.length;
        int[] state = new int[n];
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < n; i++) if (isSafe(graph, i, state)) res.add(i);
        return res;
    }

    private boolean isSafe(int[][] g, int u, int[] state) {
        if (state[u] != 0) return state[u] == 2;
        state[u] = 1;
        for (int v : g[u]) if (!isSafe(g, v, state)) return false;
        state[u] = 2;
        return true;
    }

    public static void main(String[] args) {
        LC0802_FindEventualSafeStates sol = new LC0802_FindEventualSafeStates();
        System.out.println(sol.eventualSafeNodes(new int[][]{{1,2},{2,3},{5},{0},{5},{},{}})); // [2, 4, 5, 6]
    }
}
"""),
        ("LC0815_BusRoutes.java", "LC0815 Bus Routes", """import java.util.*;

/**
 * Problem: 815. Bus Routes
 * Difficulty: Hard
 * Category: Array, Hash Table, Breadth-First Search
 *
 * Algorithm:
 * Map stops to route indices and BFS over bus routes taken from source stops until target is reached.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0815_BusRoutes {
    public int numBusesToDestination(int[][] routes, int source, int target) {
        if (source == target) return 0;
        Map<Integer, List<Integer>> stopRoutes = new HashMap<>();
        for (int r = 0; r < routes.length; r++) {
            for (int stop : routes[r]) stopRoutes.computeIfAbsent(stop, k -> new ArrayList<>()).add(r);
        }
        Queue<Integer> q = new LinkedList<>();
        Set<Integer> usedRoutes = new HashSet<>(), seenStops = new HashSet<>();
        q.offer(source); seenStops.add(source);
        int buses = 0;
        while (!q.isEmpty()) {
            buses++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int stop = q.poll();
                for (int r : stopRoutes.getOrDefault(stop, Collections.emptyList())) {
                    if (!usedRoutes.add(r)) continue;
                    for (int nextStop : routes[r]) {
                        if (nextStop == target) return buses;
                        if (seenStops.add(nextStop)) q.offer(nextStop);
                    }
                }
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        LC0815_BusRoutes sol = new LC0815_BusRoutes();
        System.out.println(sol.numBusesToDestination(new int[][]{{1,2,7},{3,6,7}}, 1, 6)); // 2
    }
}
"""),
        ("LC0827_MakingALargeIsland.java", "LC0827 Making A Large Island", """import java.util.*;

/**
 * Problem: 827. Making A Large Island
 * Difficulty: Hard
 * Category: Array, Depth-First Search, Breadth-First Search, Union Find, Matrix
 *
 * Algorithm:
 * Label every island with distinct ID >= 2 storing areas, then test flipping each 0 cell merging neighboring IDs.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0827_MakingALargeIsland {
    public int largestIsland(int[][] grid) {
        int n = grid.length, id = 2, best = 0;
        Map<Integer, Integer> area = new HashMap<>();
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 1) {
                    int sz = paint(grid, r, c, id);
                    area.put(id++, sz);
                    best = Math.max(best, sz);
                }
            }
        }
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0) {
                    Set<Integer> neighbors = new HashSet<>();
                    for (int[] d : dirs) {
                        int nr = r + d[0], nc = c + d[1];
                        if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] > 1) neighbors.add(grid[nr][nc]);
                    }
                    int merged = 1;
                    for (int nid : neighbors) merged += area.get(nid);
                    best = Math.max(best, merged);
                }
            }
        }
        return best;
    }

    private int paint(int[][] g, int r, int c, int id) {
        if (r < 0 || r >= g.length || c < 0 || c >= g.length || g[r][c] != 1) return 0;
        g[r][c] = id;
        return 1 + paint(g, r + 1, c, id) + paint(g, r - 1, c, id) + paint(g, r, c + 1, id) + paint(g, r, c - 1, id);
    }

    public static void main(String[] args) {
        LC0827_MakingALargeIsland sol = new LC0827_MakingALargeIsland();
        System.out.println(sol.largestIsland(new int[][]{{1,0},{0,1}})); // 3
    }
}
"""),
        ("LC0841_KeysAndRooms.java", "LC0841 Keys and Rooms", """import java.util.*;

/**
 * Problem: 841. Keys and Rooms
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Graph
 *
 * Algorithm:
 * Iterative BFS/DFS starting from room 0 collecting keys until all n rooms are visited.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V)
 */
public class LC0841_KeysAndRooms {
    public boolean canVisitAllRooms(List<List<Integer>> rooms) {
        boolean[] vis = new boolean[rooms.size()];
        Queue<Integer> q = new LinkedList<>();
        vis[0] = true; q.offer(0); int seen = 1;
        while (!q.isEmpty()) {
            for (int key : rooms.get(q.poll())) {
                if (!vis[key]) { vis[key] = true; seen++; q.offer(key); }
            }
        }
        return seen == rooms.size();
    }

    public static void main(String[] args) {
        LC0841_KeysAndRooms sol = new LC0841_KeysAndRooms();
        System.out.println(sol.canVisitAllRooms(Arrays.asList(Arrays.asList(1), Arrays.asList(2), Collections.emptyList()))); // true
    }
}
"""),
        ("LC0847_ShortestPathVisitingAllNodes.java", "LC0847 Shortest Path Visiting All Nodes", """import java.util.*;

/**
 * Problem: 847. Shortest Path Visiting All Nodes
 * Difficulty: Hard
 * Category: Dynamic Programming, Bit Manipulation, Breadth-First Search, Graph
 *
 * Algorithm:
 * Multi-source state-space BFS tracking pairs (node, visitedBitmask) until bitmask == (1 << n) - 1.
 *
 * Time Complexity: O(N^2 * 2^N)
 * Space Complexity: O(N * 2^N)
 */
public class LC0847_ShortestPathVisitingAllNodes {
    public int shortestPathLength(int[][] graph) {
        int n = graph.length, full = (1 << n) - 1;
        if (n == 1) return 0;
        boolean[][] seen = new boolean[n][1 << n];
        Queue<int[]> q = new LinkedList<>();
        for (int i = 0; i < n; i++) {
            q.offer(new int[]{i, 1 << i});
            seen[i][1 << i] = true;
        }
        int steps = 0;
        while (!q.isEmpty()) {
            steps++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int[] cur = q.poll();
                for (int nb : graph[cur[0]]) {
                    int nmask = cur[1] | (1 << nb);
                    if (nmask == full) return steps;
                    if (!seen[nb][nmask]) { seen[nb][nmask] = true; q.offer(new int[]{nb, nmask}); }
                }
            }
        }
        return 0;
    }

    public static void main(String[] args) {
        LC0847_ShortestPathVisitingAllNodes sol = new LC0847_ShortestPathVisitingAllNodes();
        System.out.println(sol.shortestPathLength(new int[][]{{1,2,3},{0},{0},{0}})); // 4
    }
}
"""),
        ("LC0886_PossibleBipartition.java", "LC0886 Possible Bipartition", """import java.util.*;

/**
 * Problem: 886. Possible Bipartition
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Build undirected dislike graph and verify 2-colorability across all connected components.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V + E)
 */
public class LC0886_PossibleBipartition {
    public boolean possibleBipartition(int n, int[][] dislikes) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i <= n; i++) adj.add(new ArrayList<>());
        for (int[] d : dislikes) { adj.get(d[0]).add(d[1]); adj.get(d[1]).add(d[0]); }
        int[] color = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            if (color[i] != 0) continue;
            Queue<Integer> q = new LinkedList<>();
            q.offer(i); color[i] = 1;
            while (!q.isEmpty()) {
                int u = q.poll();
                for (int v : adj.get(u)) {
                    if (color[v] == 0) { color[v] = -color[u]; q.offer(v); }
                    else if (color[v] == color[u]) return false;
                }
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0886_PossibleBipartition sol = new LC0886_PossibleBipartition();
        System.out.println(sol.possibleBipartition(4, new int[][]{{1,2},{1,3},{2,4}})); // true
    }
}
""")
    ],
    4: [
        ("LC0909_SnakesAndLadders.java", "LC0909 Snakes and Ladders", """import java.util.*;

/**
 * Problem: 909. Snakes and Ladders
 * Difficulty: Medium
 * Category: Array, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Map boustrophedon board numbers 1..N^2 to (r, c) coordinates and run unweighted shortest-path BFS for 1..6 rolls.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0909_SnakesAndLadders {
    public int snakesAndLadders(int[][] board) {
        int n = board.length, goal = n * n;
        boolean[] vis = new boolean[goal + 1];
        Queue<Integer> q = new LinkedList<>();
        q.offer(1); vis[1] = true;
        int rolls = 0;
        while (!q.isEmpty()) {
            rolls++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int cur = q.poll();
                for (int step = 1; step <= 6 && cur + step <= goal; step++) {
                    int next = cur + step;
                    int[] rc = toCoords(next, n);
                    int dest = board[rc[0]][rc[1]] != -1 ? board[rc[0]][rc[1]] : next;
                    if (dest == goal) return rolls;
                    if (!vis[dest]) { vis[dest] = true; q.offer(dest); }
                }
            }
        }
        return -1;
    }

    private int[] toCoords(int sq, int n) {
        int rowFromBottom = (sq - 1) / n;
        int r = n - 1 - rowFromBottom;
        int c = (rowFromBottom % 2 == 0) ? (sq - 1) % n : n - 1 - (sq - 1) % n;
        return new int[]{r, c};
    }

    public static void main(String[] args) {
        LC0909_SnakesAndLadders sol = new LC0909_SnakesAndLadders();
        System.out.println(sol.snakesAndLadders(new int[][]{{-1,-1},{-1,3}})); // 1
    }
}
"""),
        ("LC0934_ShortestBridge.java", "LC0934 Shortest Bridge", """import java.util.*;

/**
 * Problem: 934. Shortest Bridge
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Matrix
 *
 * Algorithm:
 * DFS labels first island as 2 while seeding BFS queue; multi-source BFS expands through water until hitting 1.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0934_ShortestBridge {
    public int shortestBridge(int[][] grid) {
        int n = grid.length;
        Queue<int[]> q = new LinkedList<>();
        boolean found = false;
        for (int r = 0; r < n && !found; r++) {
            for (int c = 0; c < n && !found; c++) {
                if (grid[r][c] == 1) { dfs(grid, r, c, q); found = true; }
            }
        }
        int steps = 0;
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int[] cur = q.poll();
                for (int[] d : dirs) {
                    int nr = cur[0] + d[0], nc = cur[1] + d[1];
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n) {
                        if (grid[nr][nc] == 1) return steps;
                        if (grid[nr][nc] == 0) { grid[nr][nc] = 2; q.offer(new int[]{nr, nc}); }
                    }
                }
            }
            steps++;
        }
        return steps;
    }

    private void dfs(int[][] g, int r, int c, Queue<int[]> q) {
        if (r < 0 || r >= g.length || c < 0 || c >= g.length || g[r][c] != 1) return;
        g[r][c] = 2; q.offer(new int[]{r, c});
        dfs(g, r + 1, c, q); dfs(g, r - 1, c, q); dfs(g, r, c + 1, q); dfs(g, r, c - 1, q);
    }

    public static void main(String[] args) {
        LC0934_ShortestBridge sol = new LC0934_ShortestBridge();
        System.out.println(sol.shortestBridge(new int[][]{{0,1},{1,0}})); // 1
    }
}
"""),
        ("LC0947_MostStonesRemoved.java", "LC0947 Most Stones Removed with Same Row or Column", """import java.util.*;

/**
 * Problem: 947. Most Stones Removed with Same Row or Column
 * Difficulty: Medium
 * Category: Hash Table, Depth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Connect each stone's row and column (~c) via Union-Find; max removable = total stones - connected components.
 *
 * Time Complexity: O(N * alphaN)
 * Space Complexity: O(N)
 */
public class LC0947_MostStonesRemoved {
    private final Map<Integer, Integer> parent = new HashMap<>();

    public int removeStones(int[][] stones) {
        parent.clear();
        for (int[] s : stones) union(s[0], ~s[1]);
        Set<Integer> roots = new HashSet<>();
        for (int[] s : stones) roots.add(find(s[0]));
        return stones.length - roots.size();
    }

    private int find(int x) {
        parent.putIfAbsent(x, x);
        if (parent.get(x) != x) parent.put(x, find(parent.get(x)));
        return parent.get(x);
    }

    private void union(int a, int b) { parent.put(find(a), find(b)); }

    public static void main(String[] args) {
        LC0947_MostStonesRemoved sol = new LC0947_MostStonesRemoved();
        System.out.println(sol.removeStones(new int[][]{{0,0},{0,1},{1,0},{1,2},{2,1},{2,2}})); // 5
    }
}
"""),
        ("LC0990_SatisfiabilityEqualityEquations.java", "LC0990 Satisfiability of Equality Equations", """/**
 * Problem: 990. Satisfiability of Equality Equations
 * Difficulty: Medium
 * Category: Array, String, Union Find, Graph
 *
 * Algorithm:
 * Union all equality pairs 'a==b' first across 26 alphabet nodes, then check every 'a!=b' has distinct roots.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0990_SatisfiabilityEqualityEquations {
    private final int[] parent = new int[26];

    public boolean equationsPossible(String[] equations) {
        for (int i = 0; i < 26; i++) parent[i] = i;
        for (String eq : equations) {
            if (eq.charAt(1) == '=') parent[find(eq.charAt(0) - 'a')] = find(eq.charAt(3) - 'a');
        }
        for (String eq : equations) {
            if (eq.charAt(1) == '!' && find(eq.charAt(0) - 'a') == find(eq.charAt(3) - 'a')) return false;
        }
        return true;
    }

    private int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }

    public static void main(String[] args) {
        LC0990_SatisfiabilityEqualityEquations sol = new LC0990_SatisfiabilityEqualityEquations();
        System.out.println(sol.equationsPossible(new String[]{"a==b","b!=a"})); // false
    }
}
"""),
        ("LC0997_FindTheTownJudge.java", "LC0997 Find the Town Judge", """/**
 * Problem: 997. Find the Town Judge
 * Difficulty: Easy
 * Category: Array, Hash Table, Graph
 *
 * Algorithm:
 * Compute net trust score (indegree - outdegree); only vertex with score n - 1 qualifies as Town Judge.
 *
 * Time Complexity: O(N + E)
 * Space Complexity: O(N)
 */
public class LC0997_FindTheTownJudge {
    public int findJudge(int n, int[][] trust) {
        int[] score = new int[n + 1];
        for (int[] t : trust) { score[t[0]]--; score[t[1]]++; }
        for (int i = 1; i <= n; i++) if (score[i] == n - 1) return i;
        return -1;
    }

    public static void main(String[] args) {
        LC0997_FindTheTownJudge sol = new LC0997_FindTheTownJudge();
        System.out.println(sol.findJudge(3, new int[][]{{1,3},{2,3}})); // 3
    }
}
"""),
        ("LC1020_NumberOfEnclaves.java", "LC1020 Number of Enclaves", """/**
 * Problem: 1020. Number of Enclaves
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Union Find, Matrix
 *
 * Algorithm:
 * Flood fill land cells reachable from all four borders to zero, then count remaining interior land cells.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1020_NumberOfEnclaves {
    public int numEnclaves(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        for (int r = 0; r < m; r++) { dfs(grid, r, 0); dfs(grid, r, n - 1); }
        for (int c = 0; c < n; c++) { dfs(grid, 0, c); dfs(grid, m - 1, c); }
        int cnt = 0;
        for (int[] row : grid) for (int cell : row) cnt += cell;
        return cnt;
    }

    private void dfs(int[][] g, int r, int c) {
        if (r < 0 || r >= g.length || c < 0 || c >= g[0].length || g[r][c] == 0) return;
        g[r][c] = 0;
        dfs(g, r + 1, c); dfs(g, r - 1, c); dfs(g, r, c + 1); dfs(g, r, c - 1);
    }

    public static void main(String[] args) {
        LC1020_NumberOfEnclaves sol = new LC1020_NumberOfEnclaves();
        System.out.println(sol.numEnclaves(new int[][]{{0,0,0,0},{1,0,1,0},{0,1,1,0},{0,0,0,0}})); // 3
    }
}
""")
    ],
    5: [
        ("LC1129_ShortestPathAlternatingColors.java", "LC1129 Shortest Path with Alternating Colors", """import java.util.*;

/**
 * Problem: 1129. Shortest Path with Alternating Colors
 * Difficulty: Medium
 * Category: Breadth-First Search, Graph
 *
 * Algorithm:
 * State BFS tracking (node, lastEdgeColor) starting from node 0 with both virtual color states.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V + E)
 */
public class LC1129_ShortestPathAlternatingColors {
    public int[] shortestAlternatingPaths(int n, int[][] redEdges, int[][] blueEdges) {
        List<List<Integer>> red = new ArrayList<>(), blue = new ArrayList<>();
        for (int i = 0; i < n; i++) { red.add(new ArrayList<>()); blue.add(new ArrayList<>()); }
        for (int[] e : redEdges) red.get(e[0]).add(e[1]);
        for (int[] e : blueEdges) blue.get(e[0]).add(e[1]);

        int[][] dist = new int[n][2];
        for (int[] row : dist) Arrays.fill(row, -1);
        dist[0][0] = dist[0][1] = 0;
        Queue<int[]> q = new LinkedList<>();
        q.offer(new int[]{0, 0}); q.offer(new int[]{0, 1});
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int u = cur[0], c = cur[1], nc = 1 - c;
            List<Integer> nexts = (nc == 0) ? red.get(u) : blue.get(u);
            for (int v : nexts) {
                if (dist[v][nc] == -1) {
                    dist[v][nc] = dist[u][c] + 1;
                    q.offer(new int[]{v, nc});
                }
            }
        }
        int[] ans = new int[n];
        for (int i = 0; i < n; i++) {
            if (dist[i][0] == -1 || dist[i][1] == -1) ans[i] = Math.max(dist[i][0], dist[i][1]);
            else ans[i] = Math.min(dist[i][0], dist[i][1]);
        }
        return ans;
    }

    public static void main(String[] args) {
        LC1129_ShortestPathAlternatingColors sol = new LC1129_ShortestPathAlternatingColors();
        System.out.println(Arrays.toString(sol.shortestAlternatingPaths(3, new int[][]{{0,1},{1,2}}, new int[][]{})));
    }
}
"""),
        ("LC1162_AsFarFromLandAsPossible.java", "LC1162 As Far from Land as Possible", """import java.util.*;

/**
 * Problem: 1162. As Far from Land as Possible
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Multi-source BFS seeding all land cells simultaneously and tracking wave distance to deepest water cell.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC1162_AsFarFromLandAsPossible {
    public int maxDistance(int[][] grid) {
        int n = grid.length;
        Queue<int[]> q = new LinkedList<>();
        for (int r = 0; r < n; r++)
            for (int c = 0; c < n; c++) if (grid[r][c] == 1) q.offer(new int[]{r, c});
        if (q.isEmpty() || q.size() == n * n) return -1;
        int dist = -1;
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!q.isEmpty()) {
            dist++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int[] cur = q.poll();
                for (int[] d : dirs) {
                    int nr = cur[0] + d[0], nc = cur[1] + d[1];
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0) {
                        grid[nr][nc] = 1; q.offer(new int[]{nr, nc});
                    }
                }
            }
        }
        return dist;
    }

    public static void main(String[] args) {
        LC1162_AsFarFromLandAsPossible sol = new LC1162_AsFarFromLandAsPossible();
        System.out.println(sol.maxDistance(new int[][]{{1,0,1},{0,0,0},{1,0,1}})); // 2
    }
}
"""),
        ("LC1192_CriticalConnectionsNetwork.java", "LC1192 Critical Connections in a Network", """import java.util.*;

/**
 * Problem: 1192. Critical Connections in a Network
 * Difficulty: Hard
 * Category: Depth-First Search, Graph, Biconnected Component
 *
 * Algorithm:
 * Tarjan's Bridge-Finding DFS tracking discovery timestamp and lowest reachable ancestor time per vertex.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V + E)
 */
public class LC1192_CriticalConnectionsNetwork {
    private int timer = 0;

    public List<List<Integer>> criticalConnections(int n, List<List<Integer>> connections) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (List<Integer> e : connections) { adj.get(e.get(0)).add(e.get(1)); adj.get(e.get(1)).add(e.get(0)); }
        int[] disc = new int[n], low = new int[n];
        Arrays.fill(disc, -1);
        List<List<Integer>> bridges = new ArrayList<>();
        dfs(0, -1, adj, disc, low, bridges);
        return bridges;
    }

    private void dfs(int u, int parent, List<List<Integer>> adj, int[] disc, int[] low, List<List<Integer>> res) {
        disc[u] = low[u] = timer++;
        for (int v : adj.get(u)) {
            if (v == parent) continue;
            if (disc[v] == -1) {
                dfs(v, u, adj, disc, low, res);
                low[u] = Math.min(low[u], low[v]);
                if (low[v] > disc[u]) res.add(Arrays.asList(u, v));
            } else {
                low[u] = Math.min(low[u], disc[v]);
            }
        }
    }

    public static void main(String[] args) {
        LC1192_CriticalConnectionsNetwork sol = new LC1192_CriticalConnectionsNetwork();
        System.out.println(sol.criticalConnections(4, Arrays.asList(Arrays.asList(0,1),Arrays.asList(1,2),Arrays.asList(2,0),Arrays.asList(1,3))));
    }
}
"""),
        ("LC1254_NumberOfClosedIslands.java", "LC1254 Number of Closed Islands", """/**
 * Problem: 1254. Number of Closed Islands
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Union Find, Matrix
 *
 * Algorithm:
 * DFS each land cell returning false if component touches boundary, true if fully water-enclosed.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1254_NumberOfClosedIslands {
    public int closedIsland(int[][] grid) {
        int m = grid.length, n = grid[0].length, count = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0 && dfs(grid, r, c)) count++;
            }
        }
        return count;
    }

    private boolean dfs(int[][] g, int r, int c) {
        if (r < 0 || r >= g.length || c < 0 || c >= g[0].length) return false;
        if (g[r][c] == 1) return true;
        g[r][c] = 1;
        boolean a = dfs(g, r + 1, c), b = dfs(g, r - 1, c), x = dfs(g, r, c + 1), y = dfs(g, r, c - 1);
        return a && b && x && y;
    }

    public static void main(String[] args) {
        LC1254_NumberOfClosedIslands sol = new LC1254_NumberOfClosedIslands();
        System.out.println(sol.closedIsland(new int[][]{{1,1,1},{1,0,1},{1,1,1}})); // 1
    }
}
"""),
        ("LC1306_JumpGameIII.java", "LC1306 Jump Game III", """import java.util.*;

/**
 * Problem: 1306. Jump Game III
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * BFS jumping from index i to i + arr[i] and i - arr[i] while negating visited values to avoid cycles.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1306_JumpGameIII {
    public boolean canReach(int[] arr, int start) {
        Queue<Integer> q = new LinkedList<>();
        q.offer(start);
        while (!q.isEmpty()) {
            int i = q.poll();
            if (arr[i] == 0) return true;
            if (arr[i] < 0) continue;
            int step = arr[i]; arr[i] = -step;
            if (i + step < arr.length) q.offer(i + step);
            if (i - step >= 0) q.offer(i - step);
        }
        return false;
    }

    public static void main(String[] args) {
        LC1306_JumpGameIII sol = new LC1306_JumpGameIII();
        System.out.println(sol.canReach(new int[]{4,2,3,0,3,1,2}, 5)); // true
    }
}
"""),
        ("LC1319_OperationsToMakeNetworkConnected.java", "LC1319 Number of Operations to Make Network Connected", """/**
 * Problem: 1319. Number of Operations to Make Network Connected
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Requires >= n - 1 cables; Union-Find counts connected components c and returns c - 1 cables to rewire.
 *
 * Time Complexity: O(E * alphaN)
 * Space Complexity: O(N)
 */
public class LC1319_OperationsToMakeNetworkConnected {
    private int[] parent;

    public int makeConnected(int n, int[][] connections) {
        if (connections.length < n - 1) return -1;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int comps = n;
        for (int[] c : connections) {
            int ra = find(c[0]), rb = find(c[1]);
            if (ra != rb) { parent[ra] = rb; comps--; }
        }
        return comps - 1;
    }

    private int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }

    public static void main(String[] args) {
        LC1319_OperationsToMakeNetworkConnected sol = new LC1319_OperationsToMakeNetworkConnected();
        System.out.println(sol.makeConnected(4, new int[][]{{0,1},{0,2},{1,2}})); // 1
    }
}
""")
    ],
    6: [
        ("LC1376_TimeNeededToInformAllEmployees.java", "LC1376 Time Needed to Inform All Employees", """import java.util.*;

/**
 * Problem: 1376. Time Needed to Inform All Employees
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * Build manager-to-subordinates tree and compute maximum cumulative informTime root-to-leaf path via DFS.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1376_TimeNeededToInformAllEmployees {
    public int numOfMinutes(int n, int headID, int[] manager, int[] informTime) {
        List<List<Integer>> subs = new ArrayList<>();
        for (int i = 0; i < n; i++) subs.add(new ArrayList<>());
        for (int i = 0; i < n; i++) if (manager[i] != -1) subs.get(manager[i]).add(i);
        return dfs(headID, subs, informTime);
    }

    private int dfs(int u, List<List<Integer>> subs, int[] time) {
        int maxChild = 0;
        for (int v : subs.get(u)) maxChild = Math.max(maxChild, dfs(v, subs, time));
        return time[u] + maxChild;
    }

    public static void main(String[] args) {
        LC1376_TimeNeededToInformAllEmployees sol = new LC1376_TimeNeededToInformAllEmployees();
        System.out.println(sol.numOfMinutes(6, 2, new int[]{2,2,-1,2,2,2}, new int[]{0,0,1,0,0,0})); // 1
    }
}
"""),
        ("LC1462_CourseScheduleIV.java", "LC1462 Course Schedule IV", """import java.util.*;

/**
 * Problem: 1462. Course Schedule IV
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Graph, Topological Sort
 *
 * Algorithm:
 * Floyd-Warshall transitive closure computes reachability matrix reach[i][j] for O(1) prerequisite queries.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC1462_CourseScheduleIV {
    public List<Boolean> checkIfPrerequisite(int numCourses, int[][] prerequisites, int[][] queries) {
        boolean[][] reach = new boolean[numCourses][numCourses];
        for (int[] p : prerequisites) reach[p[0]][p[1]] = true;
        for (int k = 0; k < numCourses; k++)
            for (int i = 0; i < numCourses; i++)
                if (reach[i][k])
                    for (int j = 0; j < numCourses; j++) reach[i][j] |= reach[k][j];
        List<Boolean> res = new ArrayList<>();
        for (int[] q : queries) res.add(reach[q[0]][q[1]]);
        return res;
    }

    public static void main(String[] args) {
        LC1462_CourseScheduleIV sol = new LC1462_CourseScheduleIV();
        System.out.println(sol.checkIfPrerequisite(2, new int[][]{{1,0}}, new int[][]{{0,1},{1,0}}));
    }
}
"""),
        ("LC1466_ReorderRoutesLeadToCityZero.java", "LC1466 Reorder Routes to Make All Paths Lead to the City Zero", """import java.util.*;

/**
 * Problem: 1466. Reorder Routes to Make All Paths Lead to the City Zero
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Graph
 *
 * Algorithm:
 * Store directed edge flags (+1 away from city, 0 reverse) in undirected adjacency list; DFS from 0 counts +1 edges.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1466_ReorderRoutesLeadToCityZero {
    public int minReorder(int n, int[][] connections) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] c : connections) {
            adj.get(c[0]).add(new int[]{c[1], 1});
            adj.get(c[1]).add(new int[]{c[0], 0});
        }
        return dfs(0, -1, adj);
    }

    private int dfs(int u, int parent, List<List<int[]>> adj) {
        int flips = 0;
        for (int[] nb : adj.get(u)) {
            if (nb[0] != parent) flips += nb[1] + dfs(nb[0], u, adj);
        }
        return flips;
    }

    public static void main(String[] args) {
        LC1466_ReorderRoutesLeadToCityZero sol = new LC1466_ReorderRoutesLeadToCityZero();
        System.out.println(sol.minReorder(6, new int[][]{{0,1},{1,3},{2,3},{4,0},{4,5}})); // 3
    }
}
"""),
        ("LC1514_PathWithMaxProbability.java", "LC1514 Path with Maximum Probability", """import java.util.*;

/**
 * Problem: 1514. Path with Maximum Probability
 * Difficulty: Medium
 * Category: Array, Graph, Heap, Shortest Path
 *
 * Algorithm:
 * Max-heap Dijkstra relaxing path probability product prob[v] = max(prob[v], prob[u] * edgeProb).
 *
 * Time Complexity: O(E log V)
 * Space Complexity: O(V + E)
 */
public class LC1514_PathWithMaxProbability {
    private static class Edge { int to; double p; Edge(int t, double pr){to=t;p=pr;} }

    public double maxProbability(int n, int[][] edges, double[] succProb, int start_node, int end_node) {
        List<List<Edge>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int i = 0; i < edges.length; i++) {
            adj.get(edges[i][0]).add(new Edge(edges[i][1], succProb[i]));
            adj.get(edges[i][1]).add(new Edge(edges[i][0], succProb[i]));
        }
        double[] best = new double[n];
        best[start_node] = 1.0;
        PriorityQueue<double[]> pq = new PriorityQueue<>((a, b) -> Double.compare(b[0], a[0]));
        pq.offer(new double[]{1.0, start_node});
        while (!pq.isEmpty()) {
            double[] cur = pq.poll();
            double pr = cur[0]; int u = (int) cur[1];
            if (u == end_node) return pr;
            if (pr < best[u]) continue;
            for (Edge e : adj.get(u)) {
                if (pr * e.p > best[e.to]) { best[e.to] = pr * e.p; pq.offer(new double[]{best[e.to], e.to}); }
            }
        }
        return 0.0;
    }

    public static void main(String[] args) {
        LC1514_PathWithMaxProbability sol = new LC1514_PathWithMaxProbability();
        System.out.println(sol.maxProbability(3, new int[][]{{0,1},{1,2},{0,2}}, new double[]{0.5,0.5,0.2}, 0, 2)); // 0.25
    }
}
"""),
        ("LC1557_MinVerticesReachAllNodes.java", "LC1557 Minimum Number of Vertices to Reach All Nodes", """import java.util.*;

/**
 * Problem: 1557. Minimum Number of Vertices to Reach All Nodes
 * Difficulty: Medium
 * Category: Graph
 *
 * Algorithm:
 * In a DAG, vertices with in-degree 0 form the unique minimal set capable of reaching every node.
 *
 * Time Complexity: O(V + E)
 * Space Complexity: O(V)
 */
public class LC1557_MinVerticesReachAllNodes {
    public List<Integer> findSmallestSetOfVertices(int n, List<List<Integer>> edges) {
        boolean[] hasIn = new boolean[n];
        for (List<Integer> e : edges) hasIn[e.get(1)] = true;
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < n; i++) if (!hasIn[i]) res.add(i);
        return res;
    }

    public static void main(String[] args) {
        LC1557_MinVerticesReachAllNodes sol = new LC1557_MinVerticesReachAllNodes();
        System.out.println(sol.findSmallestSetOfVertices(4, Arrays.asList(Arrays.asList(0,1), Arrays.asList(0,2))));
    }
}
"""),
        ("LC1631_PathWithMinimumEffort.java", "LC1631 Path With Minimum Effort", """import java.util.*;

/**
 * Problem: 1631. Path With Minimum Effort
 * Difficulty: Medium
 * Category: Array, Binary Search, Depth-First Search, Breadth-First Search, Heap
 *
 * Algorithm:
 * Dijkstra minimizing maximum absolute height delta along grid paths from (0,0) to (m-1,n-1).
 *
 * Time Complexity: O(M * N log MN)
 * Space Complexity: O(M * N)
 */
public class LC1631_PathWithMinimumEffort {
    public int minimumEffortPath(int[][] heights) {
        int m = heights.length, n = heights[0].length;
        int[][] effort = new int[m][n];
        for (int[] row : effort) Arrays.fill(row, Integer.MAX_VALUE);
        effort[0][0] = 0;
        PriorityQueue<int[]> pq = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        pq.offer(new int[]{0, 0, 0});
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!pq.isEmpty()) {
            int[] cur = pq.poll();
            int eff = cur[0], r = cur[1], c = cur[2];
            if (r == m - 1 && c == n - 1) return eff;
            if (eff > effort[r][c]) continue;
            for (int[] d : dirs) {
                int nr = r + d[0], nc = c + d[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n) {
                    int nextEff = Math.max(eff, Math.abs(heights[r][c] - heights[nr][nc]));
                    if (nextEff < effort[nr][nc]) {
                        effort[nr][nc] = nextEff;
                        pq.offer(new int[]{nextEff, nr, nc});
                    }
                }
            }
        }
        return 0;
    }

    public static void main(String[] args) {
        LC1631_PathWithMinimumEffort sol = new LC1631_PathWithMinimumEffort();
        System.out.println(sol.minimumEffortPath(new int[][]{{1,2,2},{3,8,2},{5,3,5}})); // 2
    }
}
""")
    ],
    7: [
        ("LC1791_FindCenterOfStarGraph.java", "LC1791 Find Center of Star Graph", """/**
 * Problem: 1791. Find Center of Star Graph
 * Difficulty: Easy
 * Category: Graph
 *
 * Algorithm:
 * The center of a star graph is the unique shared vertex appearing in both edges[0] and edges[1].
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC1791_FindCenterOfStarGraph {
    public int findCenter(int[][] edges) {
        return (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) ? edges[0][0] : edges[0][1];
    }

    public static void main(String[] args) {
        LC1791_FindCenterOfStarGraph sol = new LC1791_FindCenterOfStarGraph();
        System.out.println(sol.findCenter(new int[][]{{1,2},{2,3},{4,2}})); // 2
    }
}
"""),
        ("LC1905_CountSubIslands.java", "LC1905 Count Sub Islands", """/**
 * Problem: 1905. Count Sub Islands
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search, Union Find, Matrix
 *
 * Algorithm:
 * Flood fill each grid2 island completely while verifying every traversed cell is land (1) in grid1.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1905_CountSubIslands {
    public int countSubIslands(int[][] grid1, int[][] grid2) {
        int count = 0;
        for (int r = 0; r < grid2.length; r++) {
            for (int c = 0; c < grid2[0].length; c++) {
                if (grid2[r][c] == 1 && dfs(grid1, grid2, r, c)) count++;
            }
        }
        return count;
    }

    private boolean dfs(int[][] g1, int[][] g2, int r, int c) {
        if (r < 0 || r >= g2.length || c < 0 || c >= g2[0].length || g2[r][c] == 0) return true;
        g2[r][c] = 0;
        boolean ok = g1[r][c] == 1;
        ok &= dfs(g1, g2, r + 1, c);
        ok &= dfs(g1, g2, r - 1, c);
        ok &= dfs(g1, g2, r, c + 1);
        ok &= dfs(g1, g2, r, c - 1);
        return ok;
    }

    public static void main(String[] args) {
        LC1905_CountSubIslands sol = new LC1905_CountSubIslands();
        System.out.println(sol.countSubIslands(new int[][]{{1,1},{1,0}}, new int[][]{{1,1},{0,0}})); // 1
    }
}
"""),
        ("LC1926_NearestExitFromEntranceInMaze.java", "LC1926 Nearest Exit from Entrance in Maze", """import java.util.*;

/**
 * Problem: 1926. Nearest Exit from Entrance in Maze
 * Difficulty: Medium
 * Category: Array, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Level-by-level BFS from entrance returning steps when reaching any non-entrance border empty cell.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1926_NearestExitFromEntranceInMaze {
    public int nearestExit(char[][] maze, int[] entrance) {
        int m = maze.length, n = maze[0].length;
        Queue<int[]> q = new LinkedList<>();
        q.offer(entrance);
        maze[entrance[0]][entrance[1]] = '+';
        int steps = 0;
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!q.isEmpty()) {
            steps++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int[] cur = q.poll();
                for (int[] d : dirs) {
                    int nr = cur[0] + d[0], nc = cur[1] + d[1];
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && maze[nr][nc] == '.') {
                        if (nr == 0 || nr == m - 1 || nc == 0 || nc == n - 1) return steps;
                        maze[nr][nc] = '+';
                        q.offer(new int[]{nr, nc});
                    }
                }
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        LC1926_NearestExitFromEntranceInMaze sol = new LC1926_NearestExitFromEntranceInMaze();
        System.out.println(sol.nearestExit(new char[][]{{'+','+','.'},{'.','.','.'},{'+','+','+'}}, new int[]{1,2})); // 2
    }
}
"""),
        ("LC1971_FindIfPathExistsInGraph.java", "LC1971 Find if Path Exists in Graph", """/**
 * Problem: 1971. Find if Path Exists in Graph
 * Difficulty: Easy
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Union-Find joins undirected edges and returns find(source) == find(destination).
 *
 * Time Complexity: O(E * alphaN)
 * Space Complexity: O(N)
 */
public class LC1971_FindIfPathExistsInGraph {
    private int[] parent;

    public boolean validPath(int n, int[][] edges, int source, int destination) {
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (int[] e : edges) parent[find(e[0])] = find(e[1]);
        return find(source) == find(destination);
    }

    private int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }

    public static void main(String[] args) {
        LC1971_FindIfPathExistsInGraph sol = new LC1971_FindIfPathExistsInGraph();
        System.out.println(sol.validPath(3, new int[][]{{0,1},{1,2},{2,0}}, 0, 2)); // true
    }
}
"""),
        ("LC2101_DetonateTheMaximumBombs.java", "LC2101 Detonate the Maximum Bombs", """import java.util.*;

/**
 * Problem: 2101. Detonate the Maximum Bombs
 * Difficulty: Medium
 * Category: Array, Math, Depth-First Search, Breadth-First Search, Graph, Geometry
 *
 * Algorithm:
 * Build directed detonation graph where distance^2 <= radius^2 using long arithmetic; take max DFS reachability across sources.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC2101_DetonateTheMaximumBombs {
    public int maximumDetonation(int[][] bombs) {
        int n = bombs.length;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (i == j) continue;
                long dx = bombs[i][0] - bombs[j][0], dy = bombs[i][1] - bombs[j][1], r = bombs[i][2];
                if (dx * dx + dy * dy <= r * r) adj.get(i).add(j);
            }
        }
        int best = 0;
        for (int i = 0; i < n; i++) best = Math.max(best, dfs(i, adj, new boolean[n]));
        return best;
    }

    private int dfs(int u, List<List<Integer>> adj, boolean[] vis) {
        vis[u] = true;
        int cnt = 1;
        for (int v : adj.get(u)) if (!vis[v]) cnt += dfs(v, adj, vis);
        return cnt;
    }

    public static void main(String[] args) {
        LC2101_DetonateTheMaximumBombs sol = new LC2101_DetonateTheMaximumBombs();
        System.out.println(sol.maximumDetonation(new int[][]{{2,1,3},{6,1,4}})); // 2
    }
}
"""),
        ("LC2360_LongestCycleInAGraph.java", "LC2360 Longest Cycle in a Graph", """import java.util.*;

/**
 * Problem: 2360. Longest Cycle in a Graph
 * Difficulty: Hard
 * Category: Depth-First Search, Graph, Topological Sort
 *
 * Algorithm:
 * Functional graph walk tracking global discovery step; revisiting node from current traversal computes exact cycle length.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC2360_LongestCycleInAGraph {
    public int longestCycle(int[] edges) {
        int n = edges.length, step = 1, best = -1;
        int[] seenAt = new int[n];
        for (int i = 0; i < n; i++) {
            if (seenAt[i] != 0) continue;
            int startStep = step, u = i;
            while (u != -1 && seenAt[u] == 0) {
                seenAt[u] = step++;
                u = edges[u];
            }
            if (u != -1 && seenAt[u] >= startStep) best = Math.max(best, step - seenAt[u]);
        }
        return best;
    }

    public static void main(String[] args) {
        LC2360_LongestCycleInAGraph sol = new LC2360_LongestCycleInAGraph();
        System.out.println(sol.longestCycle(new int[]{3, 3, 4, 2, 3})); // 3
    }
}
""")
    ]
}
