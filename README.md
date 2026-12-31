<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@main/docs/assets/banner-dark.svg?v=dd400e19" />
  <img src="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@main/docs/assets/banner-light.svg?v=1902e8d1" width="100%" alt="" />
</picture>

**Senior DevOps and platform engineer. Founder of [Joltrin](https://joltrinhq.com).**

I build release pipelines, Kubernetes platforms and the checks that stop a bad change before it ships. Almost six years at Qualcomm. San Diego, California.

[Portfolio](https://joltrinhq.com/about/) · [LinkedIn](https://linkedin.com/in/gerardrecinto) · [Certifications](https://www.credly.com/users/gerard-louis-recinto/badges/credly)

## Joltrin

Joltrin blocks an AI agent's risky step until the steps before it are recorded, then tells the agent what's missing. It's open source: an MCP server, an Agent2Agent bridge and a Kubernetes admission gate.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@main/docs/assets/barrier-dark.svg?v=f136b2c0" />
  <img src="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@main/docs/assets/barrier-light.svg?v=d996af35" width="640" alt="drop_prod_db is blocked until take_backup and validate_backup are recorded. Then it is allowed." />
</picture>

[Try it in your browser](https://joltrinhq.com/agents/) · [Read the source](https://github.com/SharedCode/joltrin)

I started Joltrin in July 2026, gave it the name and built the integrations. Gerardo Recinto started the storage engine under it in 2015.

## Merged upstream

I contribute upstream to make software more reliable, from Kubernetes tooling to developer SDKs.
<!-- upstream-count:start -->
**[42 merged PRs across 30 external repositories](https://github.com/search?type=pullrequests&q=author%3Agerardrecinto+is%3Apr+is%3Amerged+-user%3Agerardrecinto+-user%3ASharedCode).**
<!-- upstream-count:end -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@main/docs/assets/upstream-dark.svg?v=0f27f209" />
  <img src="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@main/docs/assets/upstream-light.svg?v=bbef5e68" width="560" alt="" />
</picture>

<!-- upstream-list:start -->
- **[Istio #62986](https://github.com/istio/istio/pull/62986)**: `EqualUnordered` treated `[1, 2]` and `[1, 1]` as equal. The service model and CNI node agent both call it. Counts now have to match.
- **[FreeRTOS #1451](https://github.com/FreeRTOS/FreeRTOS/pull/1451)**: The V11.3.2 kernel zip had the files of `main`, because a branch had the same name as the tag. The release script now fetches the tag.
- **[Apple SwiftNIO SSH #271](https://github.com/apple/swift-nio-ssh/pull/271)**: EOF takes no window space, but it stayed queued when earlier data had used the window up. It now goes out right after that data.
- **[Qualcomm eld linker #2840](https://github.com/qualcomm/eld/pull/2840)**: On x86-64, debug references to removed sections pointed at the end of the image. They now get the default tombstone values.
- **[Qualcomm GenieX #1706](https://github.com/qualcomm/GenieX/pull/1706)**: A server that ignored `Range` had the whole file written at every chunk's offset. It now returns an error.
- **[Prometheus procfs #884](https://github.com/prometheus/procfs/pull/884)**: `Proc.Environ()` dropped the last variable when the file had no trailing NUL.
- **[Microsoft WIL #681](https://github.com/microsoft/wil/pull/681)**: The folder watcher now closes its directory handle before `CloseThreadpoolIo`, as the Win32 docs require.
- **[gcovr #1358](https://github.com/gcovr/gcovr/pull/1358)**: Fix crash of the LLVM reader when excluding unreachable branches.
- **[RuboCop #16780](https://github.com/rubocop/rubocop/pull/16780)**: Fix an incorrect autocorrect for Style/FormatString with a percent array argument.

Smaller fixes, docs and CI, also merged: [Sony STAMP](https://github.com/sony/stamp/pull/119) · [omni-audit](https://github.com/omni-line/omni-audit/pull/21) · [Azure kubelogin](https://github.com/Azure/kubelogin/pull/850) · [Qualcomm PatchWise](https://github.com/qualcomm/PatchWise/pull/159) · [SwiftNIO SSH on Musl](https://github.com/apple/swift-nio-ssh/pull/270) · [Argo CD](https://github.com/argoproj/argo-cd/pull/31329) · [Atlantis](https://github.com/runatlantis/atlantis/pull/6960) · [Istio docs](https://github.com/istio/istio.io/pull/17889) · [Helm](https://github.com/helm/helm/pull/32730) · [Kustomize](https://github.com/kubernetes-sigs/kustomize/pull/6314) · [Terraform AWS provider](https://github.com/hashicorp/terraform-provider-aws/pull/50289) · [Apple container](https://github.com/apple/container/pull/2639)
<!-- upstream-list:end -->

<sub>Counts refresh daily from the GitHub API. My own repos and Joltrin's are left out. Qualcomm's public repos are included.</sub>

## Projects

| Project | What it does |
|---|---|
| [embedded-networking-lab](https://gerardrecinto.github.io/embedded-networking-lab/) | C and C++ network library and a small Linux driver, with 12 network faults you can reproduce |
| [ai-accelerator-firmware-library](https://gerardrecinto.github.io/ai-accelerator-firmware-library/) | Simulated accelerator SDK: C firmware on QEMU with a C++ host layer |
| [build-board](https://gerardrecinto.github.io/build-board/) | CI gates for SDKs built from many modules, including the two above |
| [signed-release](https://gerardrecinto.github.io/signed-release/) | C++ and Python pipeline that signs its output and proves a tampered copy is rejected |
| [stig-image-factory](https://gerardrecinto.github.io/stig-image-factory/) | Builds a hardened AlmaLinux 9 image and keeps the before and after scans |
| [meshdoctor](https://gerardrecinto.github.io/meshdoctor/) | Finds the Istio and Kubernetes manifest mistakes that become 503s |
| [devops-mcp](https://gerardrecinto.github.io/devops-mcp/) | Lets an AI assistant read Kubernetes, Jenkins and cloud state without changing it |
| [macos-fleet-matrix](https://gerardrecinto.github.io/macos-fleet-matrix/) | Design and simulator for macOS CI runners that serve one job each |
| [raft](https://gerardrecinto.github.io/raft/) | Raft consensus in Go with fault injection you can replay |

More: [proofgate](https://gerardrecinto.github.io/proofgate/) · [pbm-platform-lab](https://gerardrecinto.github.io/pbm-platform-lab/) · [saas-governance-kit](https://gerardrecinto.github.io/saas-governance-kit/) · [airgap-platform-kit](https://gerardrecinto.github.io/airgap-platform-kit/) · [ai-delivery-observability-kit](https://gerardrecinto.github.io/ai-delivery-observability-kit/) · [terraform-infra-blueprints](https://gerardrecinto.github.io/terraform-infra-blueprints/) · [robo-trainer-mcp](https://gerardrecinto.github.io/robo-trainer-mcp/)

## Qualcomm

Senior Engineer, DevOps and Platform Engineering. I ran AWS infrastructure and production reliability for Qualcomm Device Cloud, AI Hub and public AI APIs.

- **CI build:** 6h 59m to about 15 minutes, by moving Git LFS to Artifactory. The Python migration used multiprocessing to migrate the git commits and multithreading to move the LFS binaries.
- **Releases:** 2+ hours to about 5 minutes, with health gates and automated rollback.
- **Jenkins:** a shared library that 44 of 53 repositories chose to adopt.
- **Storage:** crash logs move to Glacier Deep Archive after 30 days. Our AWS technical account manager estimated the savings at about $26M a year at scale.

Qualcomm Impact Award, June 2023.

## How I work

Stop the risky step and say what comes first. Let people try it before they trust it. Keep it simple enough to follow in an afternoon.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@main/docs/assets/release-dark.svg?v=c8818127" />
  <img src="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@main/docs/assets/release-light.svg?v=74885b0f" width="640" alt="Release path: push, build, sign, sync, canary, live. A failed canary rolls back." />
</picture>

## Core skills

<img src="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@main/docs/assets/skills.svg?v=c2051457" width="420" alt="" />

**Platform:** Kubernetes, EKS, AKS, Terraform, AWS, Argo CD, Helm<br>
**Delivery:** Jenkins, GitHub Actions, Artifactory, signed images, SBOM and scan gates<br>
**Code:** Python, Go, Groovy, TypeScript, Rust<br>
**Operations:** Prometheus, Grafana, rollback, incident response

B.S. Mathematics and Computer Science, UC San Diego. AWS Certified Solutions Architect Associate.

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@output/activity-dark.svg" />
  <img src="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@output/activity-light.svg" width="100%" alt="" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@output/github-snake-dark.svg" />
  <img src="https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@output/github-snake.svg" width="100%" alt="" />
</picture>
