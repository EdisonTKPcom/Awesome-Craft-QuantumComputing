<div align="center">

# Awesome Craft QuantumComputing [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.

<img src="assets/craft-quantumcomputing.svg" alt="Pixel-art evening workshop with a generic optical table, glowing nodes and a small instrument rack, labelled CRAFT QUANTUM" width="100%">

![Tools](https://img.shields.io/badge/tools-27-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-6-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-41.9k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-QuantumComputing?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-QuantumComputing?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing/commits/main)

</div>

This list covers open-source software for writing, simulating, compiling and studying quantum programs: SDKs, simulators, compilers, error-correction and mitigation libraries, chemistry and quantum-machine-learning packages, and a short set of language and learning repositories. Amazon Braket tooling also appears in Awesome Craft AWS, and NVIDIA's cuQuantum samples also appear in Awesome Craft CUDA. The Quantum Development Kit is the open toolchain around Q# and Azure Quantum. Cirq is developed by Google, but it is a quantum SDK rather than a Google Cloud product, so it is listed here rather than in Awesome Craft GCP. It is not a hardware catalogue, and it does not treat vendor roadmaps or qubit-count announcements as results. Those claims should be read as <span class="ev-goal">GOAL</span> unless a paper or a measured benchmark is cited. Descriptions come from each project's own README. Every GitHub entry below was checked on 2026-11-22.

## Contents

- [Dashboard](#dashboard)
- [SDKs](#sdks)
- [Simulators](#simulators)
- [Compilers and transpilers](#compilers-and-transpilers)
- [Error correction and mitigation](#error-correction-and-mitigation)
- [Chemistry and quantum machine learning](#chemistry-and-quantum-machine-learning)
- [Languages, libraries and learning](#languages-libraries-and-learning)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">27</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">6</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">41.9k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">12.9k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">19/27</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">6</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-22. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-22. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-22. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">41.9k</span>) and combined forks (<span class="ev-est">12.9k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (27 of 27 entries for stars, 27 of 27 for forks).
- Pushed in the last 30 days (<span class="ev-est">19/27</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-23. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Qiskit</b></td><td>SDKs</td><td align="right"><span class="ev-fact">8.0k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Cirq</b></td><td>SDKs</td><td align="right"><span class="ev-fact">5.1k</span></td><td><code>█████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Quantum Katas</b></td><td>Languages, libraries and learning</td><td align="right"><span class="ev-fact">4.9k</span></td><td><code>████████████</code></td></tr>
<tr><td align="center">4</td><td><b>PennyLane</b></td><td>SDKs</td><td align="right"><span class="ev-fact">3.5k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">5</td><td><b>TensorFlow Quantum</b></td><td>Chemistry and quantum machine learning</td><td align="right"><span class="ev-fact">2.2k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">6</td><td><b>QuTiP</b></td><td>Simulators</td><td align="right"><span class="ev-fact">2.1k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">7</td><td><b>OpenFermion</b></td><td>Chemistry and quantum machine learning</td><td align="right"><span class="ev-fact">1.8k</span></td><td><code>████</code></td></tr>
<tr><td align="center">8</td><td><b>OpenQASM</b></td><td>Languages, libraries and learning</td><td align="right"><span class="ev-fact">1.5k</span></td><td><code>████</code></td></tr>
<tr><td align="center">9</td><td><b>pyQuil</b></td><td>SDKs</td><td align="right"><span class="ev-fact">1.5k</span></td><td><code>████</code></td></tr>
<tr><td align="center">10</td><td><b>CUDA-Q</b></td><td>SDKs</td><td align="right"><span class="ev-fact">1.2k</span></td><td><code>███</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "SDKs" : 22567
    "Simulators" : 5079
    "Compilers and transpilers" : 696
    "Error correction and mitigation" : 1676
    "Chemistry and quantum machine learning" : 4355
    "Languages, libraries and learning" : 7498
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-17-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-5-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-2-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-2-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it. Archived projects, stale repositories, and cases where GitHub could not match a standard SPDX licence are flagged in the entry text.

## SDKs

Language bindings and programming frameworks for writing quantum programs. Strawberry Fields has been archived. ProjectQ has not been pushed in more than a year.

- [Amazon Braket SDK](https://github.com/amazon-braket/amazon-braket-sdk-python) - Open-source Python library that provides a framework for interacting with quantum computing hardware devices through Amazon Braket. Also listed in Awesome Craft AWS. ![Stars](https://img.shields.io/github/stars/amazon-braket/amazon-braket-sdk-python?style=flat-square&label=%E2%AD%90)
- [Cirq](https://github.com/quantumlib/Cirq) - Python package for writing, manipulating and running quantum circuits on quantum computers and simulators. ![Stars](https://img.shields.io/github/stars/quantumlib/Cirq?style=flat-square&label=%E2%AD%90)
- [CUDA-Q](https://github.com/NVIDIA/cuda-quantum) - Platform for hybrid quantum-classical computers, with C++ and Python tools including the nvq++ compiler, a runtime, and CPU and GPU backends for development and testing. Related NVIDIA simulation samples are listed in Awesome Craft CUDA. ![Stars](https://img.shields.io/github/stars/NVIDIA/cuda-quantum?style=flat-square&label=%E2%AD%90)
- [PennyLane](https://github.com/PennyLaneAI/pennylane) - Python library for building quantum algorithms, including work in quantum chemistry, quantum information, optimization and quantum machine learning. ![Stars](https://img.shields.io/github/stars/PennyLaneAI/pennylane?style=flat-square&label=%E2%AD%90)
- [ProjectQ](https://github.com/ProjectQ-Framework/ProjectQ) - Open-source software framework for quantum computing. The last push in this snapshot was 2024-04-23. ![Stars](https://img.shields.io/github/stars/ProjectQ-Framework/ProjectQ?style=flat-square&label=%E2%AD%90)
- [pyQuil](https://github.com/rigetti/pyquil) - Python library for quantum programming using Quil, the quantum instruction language developed at Rigetti Computing. ![Stars](https://img.shields.io/github/stars/rigetti/pyquil?style=flat-square&label=%E2%AD%90)
- [Qiskit](https://github.com/Qiskit/qiskit) - Open-source SDK for working with quantum computers at the level of extended quantum circuits, operators and primitives. ![Stars](https://img.shields.io/github/stars/Qiskit/qiskit?style=flat-square&label=%E2%AD%90)
- [Quantum Development Kit](https://github.com/microsoft/qdk) - Microsoft Quantum Development Kit, including tooling for the Q# language, the compiler, the standard library, a Python package and the Quantum Resource Estimator. ![Stars](https://img.shields.io/github/stars/microsoft/qdk?style=flat-square&label=%E2%AD%90)
- [Strawberry Fields](https://github.com/XanaduAI/strawberryfields) - Full-stack Python library for designing, simulating and optimizing continuous-variable quantum optical circuits. This repository has been archived. ![Stars](https://img.shields.io/github/stars/XanaduAI/strawberryfields?style=flat-square&label=%E2%AD%90)

## Simulators

Local and high-performance simulators for quantum circuits and open quantum systems.

- [Aer](https://github.com/Qiskit/qiskit-aer) - A high-performance simulator for quantum circuits written in Qiskit, including realistic noise models. The project is in reduced maintenance mode, with maintainers addressing critical bug fixes. ![Stars](https://img.shields.io/github/stars/Qiskit/qiskit-aer?style=flat-square&label=%E2%AD%90)
- [cuQuantum](https://github.com/NVIDIA/cuQuantum) - Public samples, benchmarks and the open cuQuantum Python project for the NVIDIA cuQuantum SDK. The samples are BSD 3-Clause; the SDK libraries themselves are separately licensed and generally require a proprietary install. Also listed in Awesome Craft CUDA. ![Stars](https://img.shields.io/github/stars/NVIDIA/cuQuantum?style=flat-square&label=%E2%AD%90)
- [qsim](https://github.com/quantumlib/qsim) - Fast C++ and Python library for state-vector simulation of quantum circuits. ![Stars](https://img.shields.io/github/stars/quantumlib/qsim?style=flat-square&label=%E2%AD%90)
- [QuEST](https://github.com/QuEST-Kit/QuEST) - High-performance simulator of quantum statevectors and density matrices. ![Stars](https://img.shields.io/github/stars/QuEST-Kit/QuEST?style=flat-square&label=%E2%AD%90)
- [Qulacs](https://github.com/qulacs/qulacs) - Python and C++ library for fast simulation of large, noisy or parametric quantum circuits. ![Stars](https://img.shields.io/github/stars/qulacs/qulacs?style=flat-square&label=%E2%AD%90)
- [QuTiP](https://github.com/qutip/qutip) - Open-source software for simulating the dynamics of closed and open quantum systems, with numerical backends in NumPy, SciPy and Cython. ![Stars](https://img.shields.io/github/stars/qutip/qutip?style=flat-square&label=%E2%AD%90)

## Compilers and transpilers

Circuit compilation, synthesis and optimization frameworks. The tket source now lives at Quantinuum/tket.

- [BQSKit](https://github.com/BQSKit/bqskit) - Berkeley Quantum Synthesis Toolkit, a portable quantum compiler framework. GitHub could not match a standard SPDX licence; the licence file is a BSD-style notice from Lawrence Berkeley National Laboratory and MIT. ![Stars](https://img.shields.io/github/stars/BQSKit/bqskit?style=flat-square&label=%E2%AD%90)
- [Staq](https://github.com/softwareQinc/staq) - Modern C++ library for the synthesis, transformation, optimization and compilation of quantum circuits. ![Stars](https://img.shields.io/github/stars/softwareQinc/staq?style=flat-square&label=%E2%AD%90)
- [tket](https://github.com/Quantinuum/tket) - High-performance quantum compiler that can optimize circuits for a wide range of quantum computing architectures, usually used through the pytket Python API. ![Stars](https://img.shields.io/github/stars/Quantinuum/tket?style=flat-square&label=%E2%AD%90)

## Error correction and mitigation

Stabilizer-circuit tools, matching decoders and software for mitigating noise on near-term devices.

- [Mitiq](https://github.com/unitaryfoundation/mitiq) - Python toolkit for implementing error mitigation techniques on quantum computers. ![Stars](https://img.shields.io/github/stars/unitaryfoundation/mitiq?style=flat-square&label=%E2%AD%90)
- [PyMatching](https://github.com/oscarhiggott/PyMatching) - Fast Python and C++ library for decoding quantum error-correcting codes with minimum-weight perfect matching. ![Stars](https://img.shields.io/github/stars/oscarhiggott/PyMatching?style=flat-square&label=%E2%AD%90)
- [Stim](https://github.com/quantumlib/Stim) - High-performance simulator of quantum stabilizer circuits for quantum error correction. ![Stars](https://img.shields.io/github/stars/quantumlib/Stim?style=flat-square&label=%E2%AD%90)

## Chemistry and quantum machine learning

Libraries that target chemistry, fermionic simulation or hybrid quantum-classical machine learning. PennyLane in the SDKs section also covers quantum machine learning.

- [OpenFermion](https://github.com/quantumlib/OpenFermion) - Electronic structure package for quantum computers. ![Stars](https://img.shields.io/github/stars/quantumlib/OpenFermion?style=flat-square&label=%E2%AD%90)
- [Qiskit Nature](https://github.com/qiskit-community/qiskit-nature) - Open-source framework for solving quantum mechanical natural-science problems using quantum computing algorithms. ![Stars](https://img.shields.io/github/stars/qiskit-community/qiskit-nature?style=flat-square&label=%E2%AD%90)
- [TensorFlow Quantum](https://github.com/tensorflow/quantum) - High-performance Python framework for hybrid quantum-classical machine learning. ![Stars](https://img.shields.io/github/stars/tensorflow/quantum?style=flat-square&label=%E2%AD%90)

## Languages, libraries and learning

The OpenQASM language specification, the Yao.jl framework, and the archived Quantum Katas exercise set.

- [OpenQASM](https://github.com/openqasm/openqasm) - Open Quantum Assembly Language, an imperative programming language for describing quantum circuits. ![Stars](https://img.shields.io/github/stars/openqasm/openqasm?style=flat-square&label=%E2%AD%90)
- [Quantum Katas](https://github.com/microsoft/QuantumKatas) - Programming exercises for learning Q# and quantum computing. This repository has been archived, and the last push in this snapshot was 2024-01-12. ![Stars](https://img.shields.io/github/stars/microsoft/QuantumKatas?style=flat-square&label=%E2%AD%90)
- [Yao.jl](https://github.com/QuantumBFS/Yao.jl) - Extensible, efficient open-source framework for quantum algorithm design. GitHub could not match a standard SPDX licence; the licence file is Apache-2.0. ![Stars](https://img.shields.io/github/stars/QuantumBFS/Yao.jl?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin tools, including full nodes, wallets, libraries, and related infrastructure.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware. Neuralink device firmware is not open source.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software. This list does not claim that unidentified sightings are extraterrestrial.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-QuantumComputing&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-QuantumComputing&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
