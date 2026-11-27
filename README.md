# Ring of Alefbet — Distributed Multi-Agent Consensus Architecture

**Ring of Alefbet** is a decentralized multi-agent orchestration framework designed for complex mathematical reasoning, formal verification workflows, and high-precision problem solving. 

> **Repository Notice:** This public repository hosts the high-level system architecture, topology specifications, and benchmark evaluations. The core implementation, agent prompts, and orchestration engine remain proprietary in a private repository.

---

## 1. Architectural Overview

Unlike traditional single-agent or hierarchical manager-worker setups, **Ring of Alefbet** organizes autonomous AI agents in a closed **ring topology**—where each node corresponds to a letter of the Hebrew alphabet (*Alef* through *Tav*). 

Key architectural pillars:
* **Zero-Leakage Isolation:** Agents operate in isolated execution environments without access to ground-truth answer keys.
* **Cryptographic State Locking:** Each agent commits its intermediate and final states using local cryptographic hashes / Git commits prior to consensus evaluation, preventing retroactive tampering or cross-agent bias.
* **Decentralized Consensus & Verification:** Solutions propagate through the ring topology for cross-examination before reaching an independent **Checker Agent** for final validation and deterministic tool verification (e.g., Python symbolic/numerical execution).

---

## 2. System Topology & Data Flow

```mermaid
flowchart TD
    Input([Problem Input / Mathematical Query]) --> Orchestrator[Ring Orchestrator & State Manager]
    
    subgraph RingTopology ["Ring of Alefbet (Isolated Agent Nodes)"]
        direction LR
        A["Agent א (Alef)"] --> B["Agent ב (Bet)"]
        B --> G["Agent ג (Gimel)"]
        G -.->|"... Dynamic Scaling (1 to N nodes) ..."| T["Agent ת (Tav)"]
        T --> A
    end

    Orchestrator --> RingTopology
    
    RingTopology -->|"Local Git Commit / Hash Lock"| Ledger[(Immutable Audit Log)]
    Ledger --> Checker{"Independent Checker Agent\n& Python Verifier"}
    
    Checker -->|Verified Consensus| Output([Final Signed Output])
    Checker -->|Discrepancy Detected| RingTopology
```

---

## 3. Core Components (Abstract Specification)

| Module / Layer | Responsibility | Public Interface / Protocol |
| :--- | :--- | :--- |
| **`ring-orchestrator`** | Initializes dynamic ring size ($N \in$) based on task complexity and manages turn-based context routing. | Stateless JSON message passing |
| **`alefbet-node`** | Independent reasoning unit backed by frontier LLMs (Claude 5.5 Opus / Sonnet / Haiku) with isolated memory. | `NodeProposal` schema + SHA-256 lock |
| **`memory-bus`** | Shared structured context layer allowing controlled state visibility across ring neighbors without context pollution. | Append-only state transitions |
| **`crypto-locker`** | Enforces commit-before-reveal discipline via local `git commit` timestamps and PGP signing. | `.asc` detached PGP signatures |
| **`checker-unit`** | Evaluates locked node proposals, runs deterministic Python checks, and resolves ties or unit mismatches. | `VerificationReport` schema |

---

## 4. Benchmark Performance

Evaluated across standard mathematical reasoning benchmarks (full signed telemetry available on [Hugging Face](https://huggingface.co)):

| Benchmark | Active Ring Nodes | Score | Accuracy |
| :--- | :---: | :---: | :---: |
| **AIME 2026** | 1 | 30 / 30 | **100.0%** |
| **HMMT Feb 2026** | 3 | 32 / 33 | **97.0%** |
| **GSM8K** | 18 | 1,282 / 1,319 | **97.2%** |
| **Weighted Total** | — | **1,344 / 1,382** | **97.3%** |

---

## 5. Planned Extensions: Formal Proof Verification (Lean 4)

Current research focuses on adapting the **Ring of Alefbet** consensus mechanism to formal theorem proving in **Lean 4**—assigning specialized ring nodes to lemma decomposition, tactic generation, and automated type-checking against `Mathlib`.

---

## Author & Licensing

* **Architect & Creator:** Elihu Atzmoni (`Elihu3tz`)
* **Verification Key:** Available at `huggingface.co/Elihu3tz/ring-of-alefbet`
* **License:** Architecture & Documentation © 2026 Elihu Atzmoni. All Rights Reserved.
