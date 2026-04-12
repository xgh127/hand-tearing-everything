# Alogrithm

本篇为算法笔记

## 动态规划

作为非常经典常考的问题，建议多刷题多多练习，无他，唯有练习

参考：[动态规划（基础版） - 学习计划 - 力扣（LeetCode）全球极客挚爱的技术成长平台](https://leetcode.cn/studyplan/dynamic-programming/)

### 斐波那契类型

这种类型简单来说就是线性递推：dp[i] = dp[i-1]+dp[i-2]，以及相关的变形，比如打家劫舍里的，线性递推中可以有所选择dp[i] = max(dp[i-2] + nums[i],dp[i-1]);

[70. 爬楼梯 - 力扣（LeetCode）](https://leetcode.cn/problems/climbing-stairs/?envType=study-plan-v2&envId=dynamic-programming)

[198. 打家劫舍 - 力扣（LeetCode）](https://leetcode.cn/problems/house-robber/?envType=study-plan-v2&envId=dynamic-programming)

[740. 删除并获得点数 - 力扣（LeetCode）](https://leetcode.cn/problems/delete-and-earn/description/?envType=study-plan-v2&envId=dynamic-programming)

## 图论

### 1.图的保存方式

[【图论02】动画说图的三种保存方式 降低理解门槛 邻接表 链式前向星 邻接矩阵_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1n94y1u7s2/?spm_id_from=333.337.search-card.all.click&vd_source=98c303d49a688cd2730b69b497c46ffa)

#### 1.1邻接矩阵

![image-20260411222049738](assets/image-20260411222049738.png)

无向图是一种特殊的有向图，可以直接对称去保存，当做双向的有向图即可

#### 1.2邻接表

![image-20260411222436658](assets/image-20260411222436658.png)

#### 1.3链式前向星

![image-20260411223807149](assets/image-20260411223807149.png)

视频看着很恶心，不好理解，建议手敲一遍定义，再手搓一遍存入的过程，比如下面一个：

![image-20260411224030835](assets/image-20260411224030835.png)

edge[1].to = 2                                     head[1] = 1 最近一次输入的以1为起点的边在edge中的下标为1

edge[1].w= 2

edge[1].nxt = -1 暂时还没有下一条

然后：

edge[2].to = 3                                     head[2] = 2 最近一次输入的以1为起点的边在edge中的下标为2

edge[2].w= 3

edge[2].nxt = -1 暂时还没有下一条



edge[3].to = 4                                     head[3] = 3 最近一次输入的以1为起点的边在edge中的下标为3

edge[3].w= 5

edge[3].nxt = -1 暂时还没有下一条



edge[4].to = 3                                     head[1] = 4 最近一次输入的以1为起点的边在edge中的下标为4,这里就展示了何为**头插法**

edge[4].w= 4

edge[4].nxt = head[u] = head[1] = 1



edge[5].to = 4                                     head[1] = 5 最近一次输入的以1为起点的边在edge中的下标为4,这里就展示了何为**头插法**

edge[4].w= 2

edge[4].nxt = head[u] = head[1] = 4

```C++
static const int MAXN = 110;    // 最大节点数
static const int MAXM = 6010;   // 最大边数
const int INF = 0x3f3f3f3f;
struct Edge{
    int to;
    int weight;
    int next;
} edge[MAXM];
int head[MAXN];
int idx;
void add_edge(int u, int v, int weight){
    edge[idx].to = v;
    edge[idx].weight = weight;
    edge[idx].next = head[u];
    head[u] = idx;
    idx++;
}
void init() {
    memset(head, -1, sizeof(head));
    idx = 0;
}
//使用
   init();//分配空间，添加节点
   for(auto t : times){
       add_edge(t[0],t[1],t[2]);
   }

//实现dijkstra算法
vector<int> dijkstra(int n,int k){
    vector<int> dist(n + 1, INF);
    dist[k] = 0;
        // 小根堆：(距离, 节点编号)
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    pq.emplace(0, k);
    while (!pq.empty()) {
            int d = pq.top().first;
            int u = pq.top().second;
            pq.pop();

            if (d > dist[u]) continue; //过滤「过期、无效」的旧数据,因为更新举例采用的是进堆，然后旧的距离数据并没有删除，所以要通过这样的方式过滤

            // 标准链式前向星遍历边
            for (int i = head[u]; i != -1; i = edge[i].next) {
                int v = edge[i].to;
                int w = edge[i].weight;
                if (dist[v] > dist[u] + w) {
                    dist[v] = dist[u] + w;
                    pq.emplace(dist[v], v);
                }
            }
        }
        return dist;
}
```

最后大概是这样，从一个head触发，得到一个边的链表

![image-20260411224952634](assets/image-20260411224952634.png)

刷题链接：

[743. 网络延迟时间 - 力扣（LeetCode）](https://leetcode.cn/problems/network-delay-time/solutions/909575/wang-luo-yan-chi-shi-jian-by-leetcode-so-6phc/)

### 图相关算法

除了基础的BFS，DFS外还有

#### Dijkstra算法

本质上的思想是贪心,它只适用于不含负权边的图.

证明最好的文章：

[dijkstra 详解 - 洛谷专栏](https://www.luogu.com.cn/article/s581e0wm)

[(14 封私信 / 2 条消息) 一文彻底搞懂Dijkstra算法（迪杰斯特拉算法） - 知乎](https://zhuanlan.zhihu.com/p/788846492)