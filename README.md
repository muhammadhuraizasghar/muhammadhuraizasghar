<div align="center">
  <img src="profile/hero.png" alt="Muhammad Huraiz Asghar, AI Engineer" width="100%" />
</div>

<div align="center">
  <a href="https://www.linkedin.com/in/muhammadhuraizasghar"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="https://x.com/mhuraizasghar"><img alt="X" src="https://img.shields.io/badge/X-111111?style=for-the-badge&logo=x&logoColor=white" /></a>
  <a href="mailto:huraiz@grezorea.com"><img alt="Email" src="https://img.shields.io/badge/Email-BB2430?style=for-the-badge&logo=gmail&logoColor=white" /></a>
</div>

<br />

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="profile/card-dark.svg" />
    <img src="profile/card-light.svg" alt="Terminal-style profile card with role, stack, contacts and GitHub stats" width="100%" />
  </picture>
</div>

<div align="center">

[About](#-about-me) · [System](#-how-i-build) · [Projects](#-featured-projects) · [Stack](#-technologies) · [Learning](#-learning-and-certifications) · [Connect](#-connect)

</div>

---

## 👋 About me

I am **Muhammad Huraiz Asghar**, Founder of **Grezorea** and an AI Engineer building agentic systems, LLM applications, and the evaluation tooling that makes them trustworthy in production. I am studying BS Computational Mathematics and Data Analytics at Air University, and I learn continuously through programs and courses from places like Stanford, MIT, Google, NVIDIA, and NASA.

| Identity | Focus | Building |
|---|---|---|
| AI Engineer, Founder of Grezorea | Agentic systems, LLM applications, vision models | Daily complete, tested, documented projects |
| BS Computational Mathematics and Data Analytics, Air University | Agent verification, RAG reliability, evaluation tooling | Open source with measured results |

## 🎯 Current focus

Every day I take one real problem that breaks flow in personal or organizational work, break it apart, and build a complete, tested, documented project to solve it. My work centers on three questions:

- 🔍 How do agents verify their own output before it reaches a user?
- 📚 How do LLM answers stay grounded in evidence, with citations that check out?
- 🧠 How do long-horizon agents keep the context that matters and drop the rest?

```mermaid
flowchart LR
    A[Task] --> B[Agent]
    B --> C{Verifier}
    C -- pass --> D[Answer]
    C -- fail --> E{Budget left?}
    E -- yes --> B
    E -- no --> F[Stop and report]
```

## 🏗️ How I build

Real systems are not built in five steps. This is the web I actually work through, from a raw problem to a released, measured, community-tested project, and back again.

```mermaid
flowchart TB
    subgraph Discover["1 · Discover"]
        A1[Real problem] --> A2[Who feels it]
        A2 --> A3[Current workaround]
        A3 --> A4[Cost of failure]
        A4 --> A5[Scope and non-goals]
    end
    subgraph Research["2 · Research"]
        B1[Papers and docs] --> B2[Existing tools]
        B2 --> B3[Gaps and trade-offs]
        B3 --> B4[Threats and edge cases]
        B4 --> B5[Success criteria]
    end
    subgraph Design["3 · Design"]
        C1[Architecture] --> C2[Contracts and schemas]
        C2 --> C3[Data flow]
        C3 --> C4[Failure modes]
        C4 --> C5[Budgets: time, cost, steps]
        C5 --> C6[Security and privacy]
    end
    subgraph Build["4 · Build"]
        D1[Core logic] --> D2[CLI / API / UI]
        D2 --> D3[Examples]
        D3 --> D4[Error handling]
        D4 --> D5[Logging and traces]
    end
    subgraph Verify["5 · Verify"]
        E1[Unit tests] --> E2[Integration tests]
        E2 --> E3[Evaluation suite]
        E3 --> E4[Adversarial cases]
        E4 --> E5{Verified?}
        E5 -- no --> E6[Classify failure]
        E6 --> E7[Repair inside budget]
        E7 --> D1
    end
    subgraph Release["6 · Release"]
        F1[README and docs] --> F2[PDF summary]
        F2 --> F3[CI and Docker]
        F3 --> F4[License]
        F4 --> F5[Release notes]
    end
    subgraph Grow["7 · Grow"]
        G1[Community feedback] --> G2[Issues and discussions]
        G2 --> G3[Improve old projects]
        G3 --> G4[New research questions]
    end
    Discover --> Research --> Design --> Build --> Verify
    E5 -- yes --> Release --> Grow --> Discover
```

| Phase | Questions I answer before moving on |
|---|---|
| Discover | What breaks, for whom, how often, and what does failure cost? |
| Research | What already exists, where does it fail, and what is the real gap? |
| Design | What are the contracts, budgets, failure modes and security boundaries? |
| Build | Is the core small, typed, reusable and runnable by anyone? |
| Verify | Do tests, evals and adversarial cases prove it, or only demo it? |
| Release | Can a stranger install, run, understand and trust it in minutes? |
| Grow | What did users, issues and discussions teach me for the next version? |

## ⚡ Watch an agent catch its own mistake

<img src="profile/trace.svg" alt="Animated trace: the first plan skips a discount, the verifier rejects it, and the repaired plan passes" width="100%" />

## 🚀 Featured projects

| Project | What it does | Measured result |
|---|---|---|
| [self-verifying-agent-runtime](https://github.com/muhammadhuraizasghar/self-verifying-agent-runtime) | Agent runtime with a verifier in the loop and budget-aware repair | Task success 5/10 → 10/10 with verifier on |
| [agent-context-compaction-evaluator](https://github.com/muhammadhuraizasghar/agent-context-compaction-evaluator) | Benchmarks context-compaction strategies for long-horizon agents | Extractive summary 75.6% vs truncation 14–15% at 512 tokens |
| [citation-verified-rag-api](https://github.com/muhammadhuraizasghar/citation-verified-rag-api) | RAG API that checks each claim against its citations and abstains on weak evidence | Citation precision 0.909, abstention accuracy 0.963 |
| [rattle-verified-agent-budget-guard](https://github.com/muhammadhuraizasghar/rattle-verified-agent-budget-guard) | Agent budget guard with a Rust reference and a Rattle contract specification | 16 integration tests + 1 doc-test, incl. a 10,000-operation stress test |

<details>
<summary><b>🔍 Self-verifying agent runtime</b></summary>
<br />

Every step is checked, failures are classified, and the planner repairs its plan inside step, cost and wall-time budgets.

- Verifiers check output schemas, detect no-progress loops and recompute expected results from task inputs.
- Turning the verifier on raised mean attempts from 1.00 to 1.50 and mean cost units from 1.50 to 2.50.
- Python 3.11+, no runtime dependencies in the core. Measured on a bundled deterministic suite of 10 tasks.

</details>

<details open>
<summary><b>🧠 Context compaction evaluator</b></summary>
<br />

<img src="profile/results.svg" alt="Probe success at 512 tokens: truncation 14.4%, extractive summary 75.6%, retrieval and hybrid 100%" width="100%" />

Plants facts in seeded synthetic transcripts, compacts them, then probes which facts survived.

| Strategy (512 tokens) | Probe success |
|---|---|
| Head, tail or head+tail truncation | 14.4–15.0% |
| Extractive summary | 75.6% |
| Retrieval memory | 100% |
| Hybrid summary + retrieval | 100% |

Retrieval strategies see the question when they retrieve, so treat their 100% as a best case on this benchmark.

</details>

<details>
<summary><b>📚 Citation-verified RAG API</b></summary>
<br />

- Checks each sentence for content-word coverage, exact numbers, entities and negation.
- Abstains with an explicit reason when the evidence is insufficient.
- TF-IDF baseline that needs no API keys, with FastAPI for the HTTP layer.
- Evaluated on 27 labelled questions over a 9-document sample corpus.

</details>

<details>
<summary><b>🛡️ Agent budget guard</b></summary>
<br />

- Keeps `spent + reserved <= cap`, and a refused request leaves state unchanged.
- The Rust reference is tested. The Rattle specification has **not yet been compiled or proved**.

</details>

Each project includes design documentation in its `docs/` folder. Projects are free for personal and non-commercial use; commercial use needs permission.

## 🛠️ Technologies

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Node.js](https://img.shields.io/badge/Node.js-5FA04E?style=flat-square&logo=nodedotjs&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

Also: LLM applications, AI agents, computer vision.

## 🐍 Contribution snake

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/muhammadhuraizasghar/muhammadhuraizasghar/output/snake-dark.svg" />
    <img src="https://raw.githubusercontent.com/muhammadhuraizasghar/muhammadhuraizasghar/output/snake.svg" alt="Snake eating my contribution graph" width="100%" />
  </picture>
</div>

<details>
<summary><b>🎓 Learning and certifications</b></summary>
<br />

- Stanford Code in Place (CS106A), Grade A
- NASA Open Science Essentials
- NVIDIA Omniverse Developer
- Certifications from Google, Microsoft, IBM, Meta, and the University of Illinois
- Coursework and community participation in Google Developer Groups

</details>

## 🤝 Connect

- LinkedIn: https://www.linkedin.com/in/muhammadhuraizasghar
- Email: huraiz@grezorea.com

Open to collaboration on agent verification, RAG reliability, and evaluation tooling. Issues and discussions on my repositories are welcome.
