```text
flowchart LR
U[You] --> G[Gateway - api namespace]
G --> A[Agent A - Orchestrator]
A -->|allowed| B[Agent B - Worker]
A -.->|blocked| C[Agent C - Sensitive Data]
B -->|port 443 only| X[External API]
A -.->|blocked| I[Internet]
C -.->|blocked| I
subgraph Security
CL[Cilium eBPF policies]
LK[Linkerd mTLS]
HB[Hubble logs]
end
```