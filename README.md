<div align="center">

<a href="https://joltrinhq.com/about/"><img src="docs/assets/hero.svg" alt="Gerard Louis Recinto. Roles cycle: senior DevOps and platform engineer, founder of Joltrin, Kubernetes Terraform Go and CI/CD, almost six years at Qualcomm, merged PRs in Argo CD Helm Kustomize and Prometheus." width="100%" /></a>

**Senior DevOps and platform engineer. Founder of [Joltrin](https://joltrinhq.com).**

I build release pipelines and Kubernetes platforms. I built Joltrin’s agent tools to answer two questions. Can this step run? If it’s blocked, what’s missing?

[Try Joltrin](https://joltrinhq.com/) · [Replay a Raft failure](https://gerardrecinto.github.io/raft/) · [Catch Istio 503s](https://gerardrecinto.github.io/meshdoctor/) · [Ask AI about prod](https://gerardrecinto.github.io/devops-mcp/) · [One-job macOS runner](https://gerardrecinto.github.io/macos-fleet-matrix/) · [STIG-hardened VM image](https://gerardrecinto.github.io/stig-image-factory/)

[![Portfolio](https://img.shields.io/badge/Portfolio-joltrinhq.com%2Fabout-0b7285?style=for-the-badge)](https://joltrinhq.com/about/)
[![Joltrin](https://img.shields.io/badge/Joltrin-open%20source-1f6feb?style=for-the-badge&logo=github&logoColor=white)](https://github.com/SharedCode/joltrin)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-gerardrecinto-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/gerardrecinto)
[![Credly](https://img.shields.io/badge/Credly-badges-ff6b00?style=for-the-badge)](https://www.credly.com/users/gerard-louis-recinto/badges/credly)

San Diego, California &nbsp;|&nbsp; B.S. Mathematics and Computer Science, UC San Diego &nbsp;|&nbsp; AWS Certified Solutions Architect Associate


</div>

<div align="center">

<img src="docs/assets/release-path.svg" alt="Release path: push, build, scan and sign, Argo CD, canary, live. A failed health check rolls the canary back." width="100%" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gerardrecinto/gerardrecinto/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/gerardrecinto/gerardrecinto/output/github-snake.svg" />
  <img alt="Snake eating my contribution graph" src="https://raw.githubusercontent.com/gerardrecinto/gerardrecinto/output/github-snake.svg" width="100%" />
</picture>

<img src="https://ssr-contributions-svg.vercel.app/_/gerardrecinto?chart=3dbar&flatten=1&animation=wave&animation_duration=5&animation_delay=0.06&animation_amplitude=24&animation_frequency=0.1&animation_wave_center=0_3&weeks=26&theme=cyan&format=svg&dark=true" alt="Animated 3D contribution bars for the last 26 weeks" width="100%" />

</div>

---

## What I'm building: Joltrin

If an agent tries to drop a database before it records the required steps, Joltrin blocks the request and tells it what’s missing. [Try it in your browser](https://joltrinhq.com/agents/).

<img src="docs/assets/barrier-demo.svg" alt="Animation: drop_prod_db is blocked, validate_backup is blocked, take_backup is allowed, validate_backup is allowed, then drop_prod_db is allowed." width="100%" />

I founded it with Gerardo Recinto, who wrote the storage engine, and built the integrations below.

| Piece | What it does |
|---|---|
| **MCP server** | Exposes the verification engine to agents over the Model Context Protocol. One-line install, prebuilt binaries on every release, structured errors on blocked requests. |
| **A2A agent and bridge** | An Agent2Agent endpoint over the same engine, plus an MCP-to-A2A bridge with tests and setup docs. |
| **Kubernetes admission gate** | A validating webhook, standard library only. The API server refuses a delete until the steps before it are recorded for that trace. cert-manager manifests, Prometheus counters, audit log, signed and scanned image. |
| **Clients and examples** | A LangGraph agent over MCP that recovers from a block, and a Rust client for the gate command. |
| **Delivery** | Race, coverage and staticcheck gates, release pipeline, site deploy and rollback. |

The commit history is public, so every row can be checked: [SharedCode/joltrin](https://github.com/SharedCode/joltrin).

---

## Merged upstream

I fix bugs and docs in other projects too. As of December 2026, 30 of my pull requests are merged in 22 outside repositories.

<a href="https://github.com/search?q=author%3Agerardrecinto+is%3Apr+is%3Amerged+-user%3Agerardrecinto+-user%3ASharedCode&type=pullrequests"><img src="docs/assets/merged-upstream.svg" alt="Animation: my pull requests merging into main at Istio, Prometheus procfs, Microsoft WIL, Sony STAMP, Apple SwiftNIO SSH, Qualcomm GenieX, Argo CD and Helm." width="100%" /></a>

Read the diffs: [Istio](https://github.com/istio/istio/pull/62986) · [procfs](https://github.com/prometheus/procfs/pull/884) · [WIL](https://github.com/microsoft/wil/pull/681) · [STAMP](https://github.com/sony/stamp/pull/119) · [SwiftNIO SSH](https://github.com/apple/swift-nio-ssh/pull/270) · [GenieX](https://github.com/qualcomm/GenieX/pull/1707) · [Argo CD](https://github.com/argoproj/argo-cd/pull/31329) · [Helm](https://github.com/helm/helm/pull/32730) · [Kustomize](https://github.com/kubernetes-sigs/kustomize/pull/6314) · [Terraform AWS provider](https://github.com/hashicorp/terraform-provider-aws/pull/50289) · [Atlantis](https://github.com/runatlantis/atlantis/pull/6960) · [all of them](https://github.com/search?q=author%3Agerardrecinto+is%3Apr+is%3Amerged+-user%3Agerardrecinto+-user%3ASharedCode&type=pullrequests)

---

## My work at Qualcomm

**Senior Engineer, DevOps and Platform Engineering at Qualcomm**. AWS infrastructure and production reliability for Qualcomm Device Cloud, AI Hub and public AI APIs on Kubernetes, EKS and Terraform.

| Result | How |
|---|---|
| **Hundreds of Jenkins pipelines** across 10 product lines | A versioned shared library teams chose to adopt (44 of 53 repositories) |
| **CI build: 6h 59m to about 15 min** | Git LFS to Artifactory, plus a Python 3 multiprocessing script |
| **Release: 2+ hours to about 5 minutes. Recovery of a bad feature-environment deploy: about 30 to about 2 minutes** | Health gates and automated rollback |
| **Crash logs moved to Glacier Deep Archive after 30 days, about $26M a year at scale** | S3 lifecycle rule. The figure is our AWS technical account manager's estimate |

Qualcomm Impact Award, June 2023. These come from my professional work. They are not Joltrin customer results, and no employer or vendor endorses Joltrin.

---

## Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white)
![Groovy](https://img.shields.io/badge/Groovy-4298B8?style=flat-square&logo=apachegroovy&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-D24939?style=flat-square&logo=jenkins&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white)

AI agents: Model Context Protocol, Agent2Agent, guardrails that gate risky steps. Cloud and Kubernetes: admission control, cert-manager, Prometheus, network policy, Kyverno image checks on AKS, kind cluster tests. Delivery: signed and scanned container images, Cloudflare deploys with rollback, Playwright tests in three browsers.

---

## Live stats

<div align="center">

<a href="https://github.com/gerardrecinto"><img src="https://raw.githubusercontent.com/gerardrecinto/gerardrecinto/output/github-stats.svg" alt="GitHub stats" height="190" /></a>
<a href="https://github.com/gerardrecinto"><img src="https://streak-stats.demolab.com?user=gerardrecinto&theme=react&background=20232A&hide_border=true" alt="Contribution streak" height="190" /></a>

<img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=gerardrecinto&theme=react" alt="Repositories per language" width="32%" />
<img src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=gerardrecinto&theme=react" alt="Most committed language" width="32%" />
<img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=gerardrecinto&theme=react" alt="Profile details" width="32%" />

<img src="https://skillicons.dev/icons?i=go,python,rust,kubernetes,terraform,aws,jenkins,githubactions,prometheus,grafana,docker,linux&perline=12" alt="Skills" />

</div>

Cards come from public services and show GitHub activity only.

---

## Selected work

Public repos with CI. Each README says what it does and how to run it.

| Project | What it is | Stack |
|---|---|---|
| [**Joltrin**](https://github.com/SharedCode/joltrin) | MCP and A2A servers, Kubernetes admission gate, release pipeline | Go, Rust, Kubernetes |
| [**saas-governance-kit**](https://gerardrecinto.github.io/saas-governance-kit/) | SCIM 2.0 server, SAML and OIDC validators, Slack and GitHub audit clients, SOC 2 evidence report | Python, Terraform, GitHub Actions |
| [**airgap-platform-kit**](https://gerardrecinto.github.io/airgap-platform-kit/) | Puppet and Hiera baseline aligned to a STIG subset, hardened Helm chart, checksum-verified image bundles | Puppet, Helm, Ansible, RKE2 |
| [**ai-delivery-observability-kit**](https://gerardrecinto.github.io/ai-delivery-observability-kit/) | Multi-tenant OpenTelemetry config, per-tenant cost and quota code, canary promote or rollback gate | OpenTelemetry, Prometheus, Argo Rollouts |
| [**terraform-infra-blueprints**](https://github.com/gerardrecinto/terraform-infra-blueprints) | Terraform modules validated in CI with fmt, validate and Trivy | Terraform, GitHub Actions |
| [**robo-trainer-mcp**](https://github.com/gerardrecinto/robo-trainer-mcp) | MCP server for workout profiles and plans, validated tool inputs. Not medical advice | Python, MCP |
| [**proofgate**](https://github.com/gerardrecinto/proofgate) | Semantic diff and invariant proofs for access policy changes | Ruby, Rust, Go, WebAssembly |
| [**pbm-platform-lab**](https://github.com/gerardrecinto/pbm-platform-lab) | Synthetic claim adjudicator on Kubernetes with a canary that rolls itself back | Argo CD, Istio, Redis |

---

## How I work

- **Stop the risky step, then say what comes first.** A good pipeline tells you which check to run, not only that it failed.
- **Let people try it before they trust it.** Run it in the browser, read the source.
- **Keep the workflow readable.** The automation that lasts is the kind a new engineer can follow in an afternoon.

---

<div align="center">

Full portfolio, experience and badges: **[joltrinhq.com/about](https://joltrinhq.com/about/)**

</div>
