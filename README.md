# C4-CELIUM-AGENTS

Zero-trust networking for multi-agent AI systems on Kubernetes. Each agent runs in an isolated pod, with Cilium eBPF default-deny policies, Linkerd mTLS encryption and Hubble audit logs. Agents can only talk over explicitly allowed paths.

## Architecture

![C4-CELIUM-AGENTS architecture](docs/architecture.svg)

<details>
<summary>Mermaid source</summary>

```mermaid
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

</details>
