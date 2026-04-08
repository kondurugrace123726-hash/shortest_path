
import heapq

def solve():
    N, M, K = map(int, input().split())
    
    graph = [[] for _ in range(N + 1)]
    for _ in range(M):
        u, v, w = map(int, input().split())
        graph[u].append((v, w))
        graph[v].append((u, w))
    
    magic = [[] for _ in range(N + 1)]
    for _ in range(K):
        a, b = map(int, input().split())
        magic[a].append(b)
        magic[b].append(a)
    
    INF = float('inf')
    dist = [[INF] * (K + 1) for _ in range(N + 1)]
    
    pq = [(0, 1, 0)]
    dist[1][0] = 0
    
    while pq:
        cost, node, used = heapq.heappop(pq)
        
        if cost > dist[node][used]:
            continue
        
        for nei, w in graph[node]:
            if cost + w < dist[nei][used]:
                dist[nei][used] = cost + w
                heapq.heappush(pq, (cost + w, nei, used))
        
        if used < K:
            for nei in magic[node]:
                if cost < dist[nei][used + 1]:
                    dist[nei][used + 1] = cost
                    heapq.heappush(pq, (cost, nei, used + 1))
    
    ans = min(dist[N])
    print(ans if ans != float('inf') else -1)

solve()