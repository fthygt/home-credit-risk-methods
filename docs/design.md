# Designing a review system

A conceptual pattern for historical evaluation and controlled inference. The included code implements only a local synthetic exercise.

```mermaid
flowchart LR
  subgraph Offline
    A[Entity snapshots] --> J[One row per decision]
    E[Prior events] --> T[Filter by availability time]
    T --> G[Aggregate before joining]
    G --> J
    J --> Q[Quality checks]
    Q --> M[Reporting marts]
    Q --> F[Versioned feature contract]
    F --> V[Train and validate]
    V --> H[Independent evaluation]
    H --> D[Review report]
    M --> D
  end
  subgraph Serving
    I[Authorized input] --> C[Schema validation]
    C --> P[Private inference]
    P --> L[Idempotent result ledger]
    L --> R[Human review]
  end
  H -. approval required .-> P
```

## Data engineering

In a warehouse such as BigQuery, declare upstream tables as sources and downstream relationships as dbt references. Preserve raw event grain in staging. Aggregate related histories separately to prevent a many-to-many join from multiplying amounts. Left join the summaries to the decision population.

Test both key uniqueness and full population coverage. A unique table can still omit people. Check a sample of missing histories separately from histories with zero recorded events. For late-arriving records, require that both the event and its availability precede the decision.

## Feature and deployment contracts

Keep identifiers for joins only. Split before fitting imputers, encoders or feature selection. Verify units, availability, column order, missingness and supported categories. Where historical inputs are unavailable online, define a separate model with its own evidence.

A release review should compare offline and online transformations on controlled examples, verify the frozen artifact and dependencies, and reject invalid inputs before scoring. Use independent evidence for acceptance of input, prediction and notification. Retrying a delivery must not create a second decision.

[Evaluation and responsible use](evaluation.md) · [Overview](../README.md)
