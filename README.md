# Awesome AI Coding Tools

<!-- growth-v2:start -->
[![Choose the right AI coding stack: compare tools, explore memory and estimate costs](docs/growth/v4/social-card.png)](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/)

[![Catalog checks](https://github.com/mahmoudsajjadi/awesome-ai-coding-tools/actions/workflows/growth-quality.yml/badge.svg)](https://github.com/mahmoudsajjadi/awesome-ai-coding-tools/actions/workflows/growth-quality.yml)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)

**Choose AI coding tools that fit your workflow, hardware and budget.** A free, open developer guide with interactive calculators, a source-linked catalog and reproducible measurement tools. No account required.

[**Launch the decision guide →**](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/) · [Find my stack](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/growth/stack.html) · [Compare tools](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/#catalog)

**New: [Which coding model fits my GPU?](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/growth/v5/index.html)** Compare named model memory estimates with official architecture sources. [8–32 GiB hardware cheat sheet](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/growth/v5/hardware-guide.html).

## Start here

| Your question | Resource |
| --- | --- |
| Which model fits my GPU? | [Context & memory explorer](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/growth/v4/memory-explorer.html) · [GPU calculator](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/#calculator) |
| Which tools support local inference? | [Documentation-backed local shortlist](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/growth/v4/local-coding.html) |
| How much will AI coding cost? | [Monthly cost calculator](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/#cost) |
| Which tools are open source or free-labeled? | [Open-source list](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/growth/open-source.html) · [Free-labeled list](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/growth/free-tools.html) |
| What evidence is available? | [Catalog pulse](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/growth/v4/catalog-pulse.html) · [Hardware lab](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/growth/hardware-lab.html) |
| How do I configure a tool? | [Configuration vault](configs/) · [Hardware guide](docs/HARDWARE_GUIDE.md) |

Catalog metadata is not independent testing. Free clients may have inference costs. Memory calculations are estimates, not measured performance. [Methodology](https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/growth/methodology.html).

If the guide saved you time, [star it on GitHub](https://github.com/mahmoudsajjadi/awesome-ai-coding-tools) to keep it handy, or [contribute a correction](CONTRIBUTING.md).

**Research & Collaboration:** This catalog and dataset are part of [**CodeAI Atlas: An Open Dataset and Framework for AI Coding Agents**](https://www.preprints.org/manuscript/202612.1778) (Preprints.org, Dec 2026) — [**Working Draft (v2-dev) & Author Tracker**](https://github.com/mahmoudsajjadi/awesome-ai-coding-tools/tree/main/paper) · [**Draft PDF**](https://github.com/mahmoudsajjadi/awesome-ai-coding-tools/blob/main/paper/main.pdf). Contributors who submit PRs, hardware measurements, or verified evidence and want to collaborate on the broader research project (including potential co-authorship for substantial contributions) are welcome to reach out via an issue or PR.
<!-- growth-v2:end -->


---

## Contents

- [Visual Decision Guide](#visual-decision-guide)
- [How to Choose](#how-to-choose)
- [Catalog](#catalog)
  - [Standalone Agentic IDEs](#standalone-agentic-ides)
  - [1-Click Editor Extensions](#1-click-editor-extensions)
  - [Terminal & CLI Pair Programmers](#terminal--cli-pair-programmers)
  - [Running Agents in Parallel](#running-agents-in-parallel)
  - [Model Context Protocol (MCP) Servers for Coding](#model-context-protocol-mcp-servers-for-coding)
  - [Top Open-Weight Coding Models](#top-open-weight-coding-models)
  - [Local Execution Engines (Private & Offline)](#local-execution-engines-private--offline)
  - [Automated Testing, QA & Code Review](#automated-testing-qa--code-review)
  - [Autonomous Software Engineers (SWE-bench)](#autonomous-software-engineers-swe-bench)
- [Documentation & Deep Dives](#documentation--deep-dives)
- [Changelog](#changelog)
- [Contributing](#contributing)

---

## Visual Decision Guide

### 1. By Experience & Autonomy Level

```mermaid
flowchart TD
    Start["Where are you in your AI coding journey?"] --> Q1{"What is your goal?"}
    
    Q1 -->|"Beginner / In-Editor"| L1["🌱 Level 1: Beginner<br/>Cursor, Windsurf, Continue.dev, Codeium<br/>• Zero terminal setup<br/>• In-editor ghost-text autocomplete<br/>• Sidecar chat & multi-file composer"]
    
    Q1 -->|"Intermediate / Terminal & Local"| L2["⚡ Level 2: Intermediate<br/>Claude Code, Aider, Ollama, Qwen2.5-Coder<br/>• Terminal git workflows<br/>• Multi-file automated edits with test loops<br/>• 100% private offline models (Ollama/vLLM)"]
    
    Q1 -->|"Expert / Autonomous Systems"| L3["🔬 Level 3: Expert<br/>SWE-agent, OpenHands, mini-SWE-agent<br/>• Autonomous issue & PR resolution<br/>• Tree-sitter AST & repo-map reasoning<br/>• SWE-bench empirical evaluation"]
    
    style L1 fill:#e1f5fe,stroke:#0288d1,stroke-width:2px
    style L2 fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    style L3 fill:#ede7f6,stroke:#7e57c2,stroke-width:2px
```

### 2. By Development Environment

```mermaid
flowchart TD
    EnvStart["Select your primary coding environment"] --> E1{"Environment Focus"}
    
    E1 -->|"Dedicated AI IDE"| IDE["Agentic IDEs<br/>• Cursor, Windsurf, Zed, Trae"]
    E1 -->|"VS Code / JetBrains Extensions"| EXT["Editor Extensions<br/>• Continue.dev, Codeium"]
    E1 -->|"Terminal / CLI Pair Programming"| CLI["CLI Pair Programmers<br/>• Claude Code, Aider, OpenCode"]
    E1 -->|"Zero Cloud / 100% Offline"| LOCAL["Local LLM Stack<br/>• Ollama, vLLM, Qwen2.5-Coder"]
    E1 -->|"Autonomous CI / GitHub Sandboxes"| AUTO["SWE-bench & Cloud Agents<br/>• mini-SWE-agent, OpenHands, Jules"]

    IDE -.-> Matrix["Compare in Tool Decision Matrix ➔"]
    EXT -.-> Matrix
    CLI -.-> Matrix
    LOCAL -.-> Matrix
    AUTO -.-> Matrix

    click Matrix "docs/TOOL_DECISION_MATRIX.md" "Open Tool Decision Matrix"
```

---

## How to Choose

Use these questions to narrow down the right tool for your setup:

1. **Where do you want to code?**
   - *In a dedicated AI editor:* Choose [Cursor](https://www.cursor.com/) (widely adopted VS Code fork) or [Windsurf](https://windsurf.com/) (real-time flow tracking).
   - *Inside your existing VS Code or JetBrains:* Install [Continue.dev](https://github.com/continuedev/continue) (open source) or [Codeium](https://codeium.com/).
   - *Directly in your terminal / CLI:* Use [Claude Code](https://code.claude.com/docs) (Anthropic CLI) or [Aider](https://github.com/paul-gauthier/aider) (git-integrated pairing).

2. **Do you require 100% offline privacy and zero API fees?**
   - Run a local model using [Ollama](https://ollama.com/) or [vLLM](https://github.com/vllm-project/vllm) serving [Qwen2.5-Coder](https://github.com/QwenLM/Qwen2.5-Coder) or [Devstral Small 2 (24B)](https://mistral.ai/news/devstral-2/), paired with [Aider](https://github.com/paul-gauthier/aider) or [Continue.dev](https://github.com/continuedev/continue). See the [Hardware & VRAM Guide](docs/HARDWARE_GUIDE.md).

3. **Need a side-by-side trade-off analysis across archetypes (IDE vs CLI vs Async vs Local)?**
   - Consult the [Tool Decision Matrix](docs/TOOL_DECISION_MATRIX.md) for licensing, privacy posture, pricing, and suitability across tools.

4. **Curious about real-world daily developer workflows?**
   - Read the [Maintainer's Development Setup](docs/MAINTAINER_SETUP.md) for opinionated notes on terminal, editor, agent pairing, and local model orchestration.

5. **Do you need multi-agent orchestration or parallel sessions?**
   - Manage multiple worktrees and concurrent agent sessions using [cmux](https://github.com/manaflow-ai/cmux), [Claude Squad](https://github.com/smtg-ai/claude-squad), [MulmoTerminal](https://github.com/receptron/mulmoterminal), or [Vibe Kanban](https://github.com/BloopAI/vibe-kanban).

6. **Do you want automated PR reviews or regression testing in CI?**
   - Integrate [CodeRabbit](https://coderabbit.ai/) for pull-request reviews, [Cover-Agent](https://github.com/Codium-ai/cover-agent) for test coverage generation, or [Keploy](https://github.com/keploy/keploy) for zero-code network regression tests.

7. **Are you researching autonomous software agents?**
   - Benchmark or build on [SWE-agent](https://github.com/princeton-nlp/SWE-agent) and [OpenHands](https://github.com/All-Hands-AI/OpenHands). See empirical leaderboard results in [Benchmarks](docs/BENCHMARKS.md).

---

## Catalog

<!-- CATALOG_START -->

### Standalone Agentic IDEs

- [Antigravity](https://antigravity.google) — Advanced agentic development platform with paired-programming agents, terminal sandboxes, multi-agent collaboration, and artifact canvas rendering.
- [Cursor](https://www.cursor.com/) — The most widely adopted AI-native editor. A fork of VS Code with instant codebase indexing, multi-file edits (Composer), and inline terminal error fixing.
- [Google Jules](https://jules.google/) — Asynchronous GitHub agent that clones repositories in cloud sandboxes, navigates issues, runs test suites, and opens verified pull requests autonomously.
- [Kiro](https://kiro.dev/) — Next-generation agentic IDE featuring real-time collaborative agents and multi-file intent parsing.
- [PearAI](https://trypear.ai/) — Open-source alternative to Cursor built on VS Code with transparent model routing and customizable backends.
- [Trae](https://www.trae.ai/) — Adaptive AI-powered IDE by ByteDance featuring Claude 3.5 Sonnet / GPT-4o integration, workspace-wide context indexing, and agentic code transformation.
- [Verboo Code](https://github.com/verbeux-ai/verboo-code-v2) — MIT-licensed Tauri desktop coding agent for local project workspaces. Model inference uses a Verboo account and cloud-hosted models.
- [Volt](https://github.com/LeulAria/volt) — Open-source (MIT) agentic IDE built on the VS Code core that drives Claude Code and Codex agent CLIs over ACP and supports local LLMs via Ollama, with hunk-level review of agent edits and Git checkpoints.
- [Windsurf](https://windsurf.com/) — Agentic IDE by Codeium featuring "Flows" that track real-time developer context and synchronized multi-step edits.
- [Zed](https://zed.dev/) — Lightning-fast, GPU-accelerated code editor written in Rust with deep model integration and multi-model assistant panels.

### 1-Click Editor Extensions

- [Codeium](https://codeium.com/) — Free AI code completion and chat extension for 40+ IDEs with low latency and enterprise self-hosting options.
- [Continue.dev](https://github.com/continuedev/continue) — The leading open-source extension for VS Code and JetBrains; connects to cloud models or local models (Ollama, LM Studio).
- [Supermaven](https://supermaven.com/) — Inline code completion engine featuring Babble architecture (acquired by Cursor; standalone product sunsetted).
- [Tabby](https://github.com/TabbyML/tabby) — Self-hosted AI coding assistant server; an open-source, private alternative to GitHub Copilot.

### Terminal & CLI Pair Programmers

- [Aider](https://github.com/paul-gauthier/aider) — Command-line AI pair programmer that parses your repository into a Tree-sitter map, edits multiple files, runs lint/test commands, and automatically commits atomic git diffs.
- [Avante.nvim](https://github.com/yetone/avante.nvim) — Neovim plugin designed to emulate Cursor AI's multi-file editing capabilities natively in Lua.
- [Claude Code](https://code.claude.com/docs) — Agentic command-line tool capable of autonomous directory indexing, running bash commands, handling git diffs, and orchestrating complex multi-file refactors.
- [claude-kk](https://github.com/kk43994/claude-kk) — Open-source (MIT) desktop client that installs and configures a Claude Code environment in one click, so users can sign in and start building without manual setup.
- [Claude Limit Saver](https://github.com/aaqilmohamedkt/claude-limit-saver) — Open-source (MIT) zero-dependency Rust CLI that compresses prompts, chat history, logs, and JSON locally before they reach Claude, with token estimation and budget tracking so usage limits last longer. Install with `cargo install claude-limit-saver`.
- [Cline](https://github.com/cline/cline) — Autonomous coding agent extension for VS Code that executes terminal commands, inspects local browser previews, and requests human-in-the-loop permission.
- [Codex Desk](https://github.com/blucca/codex-desk) — Free, MIT-licensed local browser workbench for existing Codex CLI conversations: search saved decisions, read original history, prepare follow-ups, and explicitly continue the same native thread. Uses the installed CLI and current provider settings; model usage costs and local-model availability follow that Codex configuration.
- [Codewhale](https://github.com/codewhale-hq/Codewhale) — Open-source (MIT) terminal coding agent written in Rust that supports any model and splits tasks across multiple agents.
- [Codex CLI](https://github.com/openai/codex) — Command-line interface for OpenAI's coding models optimized for fast in-terminal code modifications and script execution.
- [DeepSeek-Reasonix](https://github.com/esengine/DeepSeek-Reasonix) — Open-source (MIT) coding agent for software engineering tasks.
- [Flisk](https://github.com/flisk-sh/flisk) — Agent-first local environment generator and CLI that automatically configures Docker Compose, Tilt, and Traefik stacks from an empty directory so coding agents can focus on application code.
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's command-line agent utilizing 1M+ token context windows to ingest entire repositories for refactoring and debugging.
- [Goose](https://github.com/block/goose) — Open-source, extensible AI agent by Block that automates engineering tasks, script execution, and multi-tool workflows directly from the terminal.
- [Imagera Code](https://imagera.ai/code) — Paid terminal coding agent (CLI, built on OpenCode) that reads and edits a project, runs commands and tests, and works headless or through ACP and MCP; one plan covers Claude, GPT, Gemini and other models.
- [jcode](https://github.com/1jehuang/jcode) — Open-source (MIT) Rust coding agent harness built for multi-agent development workflows.
- [Kilo Code](https://github.com/Kilo-Org/kilocode) — Open-source terminal-based developer coding assistant engineered for low latency workflows.
- [Mentat](https://github.com/AbanteAI/archive-old-cli-mentat) — Open-source AI tool capable of coordinating git workflows directly in the terminal (historical CLI archived; team pivoted to MentatBot).
- [Mercury CLI](https://github.com/Whq02/MercuryCLI) — Open-source (Apache-2.0) terminal coding CLI with a built-in debugger (bundled Python/JS adapters), 57-language syntax-tree search and rewrite, and cloud or local LLMs (Ollama, vLLM, llama.cpp).
- [OMK](https://github.com/dmae97/omk) — Open-source multi-agent coding CLI for the terminal (TypeScript, MIT). Switch models mid-session; finish goals only when your test passes.
- [Open Max](https://github.com/Max17190/open-max) — Open-source (MIT) high-performance, self-extensible terminal coding agent harness in Rust, optimized for prompt caching. Writes new tools and skills as files and calls them on its next step; works with OpenAI-compatible, Anthropic, and local models (Ollama, vLLM, llama.cpp).
- [OpenCode](https://github.com/anomalyco/opencode) — Provider-agnostic open-source terminal coding agent harness supporting custom agent loops, local model routing, and unified diff execution.
- [Open Interpreter](https://github.com/openinterpreter/openinterpreter) — Open-source (Apache-2.0) terminal coding agent that runs code locally and supports open-weight models.
- [Qwen Code](https://github.com/QwenLM/qwen-code) — Open-source AI coding agent CLI by QwenLM for terminal-based code editing, debugging, and repository workflows.
- [Roo Code](https://github.com/RooVetGit/Roo-Code) — Community-driven autonomous coding assistant extension for VS Code (repository archived May 2026).
- [RTK (Rust Token Killer)](https://github.com/rtk-ai/rtk) — Single-binary Rust CLI proxy that reduces LLM token consumption on common developer commands with zero external dependencies.
- [Ruvo](https://github.com/nri99/ruvo) — Open-source (MIT) terminal (`asc`) and web coding agent that runs on local models via llama.cpp; it checks its own work after every edit (`node --check`, `tsc`, `cargo check`, `py_compile`) and enforces its permission modes on the server.
- [Xenon](https://github.com/xianyu-sheng/Xenon) — CLI coding agent that records every session event in an append-only hash chain verifiable on demand via `/evidence`, enforces deterministic hollow-answer checks, and exports manual verification checklists with multi-model and MCP client support.

### Running Agents in Parallel

- [Agent Teams](https://agentteams.live/) — Open-source orchestrator that groups coding agents into teams to divide and execute tasks autonomously (300+ models, 200+ LLM providers). Supports local models through Ollama and other OpenAI-compatible endpoints.
- [AgentsChat](https://github.com/swswordholy-tech/AgentsChat) — Apache-2.0 multi-agent protocol, MCP plugin (`npx agentschat-mcp@latest`), SDKs, and desktop client (plus optional local `node:sqlite` hub) connecting Claude Code, Codex, OpenClaw, and Hermes sessions across shared coordination rooms; local/custom models depend on the connected CLI/MCP client. Hosted rooms, proposals, voting, OKRs, and BYO-CLI sandboxes live at `agents-chat.com` (free tier + paid marketplace credits).
- [AgentsMesh](https://github.com/AgentsMesh/AgentsMesh) — Platform for scheduling and isolating multiple coding agents across distributed workstations.
- [Althar](https://github.com/AltharIDE/althar) — Desktop ADE that turns requests into tasks, assigns coding agents, and has another model review the changes. Local models are supported through OpenCode.
- [Bivy](https://github.com/bivysh/bivy) — Workspace that runs Claude Code, Codex, OpenCode, Pi and other agent CLIs as sessions on your own Mac or Linux machines or a hosted cloud computer, steered from a browser or phone, with approvals and automations started by GitHub, CI or a schedule. Local models via Ollama, LM Studio or vLLM endpoints for Pi; MIT, self-hostable.
- [Briareus](https://briareus.argonixy.com/) — Mac app (macOS 12 or later) that keeps several Claude accounts open side by side, moves Claude Code sessions between them, and stops a message sent from an account that is not assigned to that client's folders. Codex and Grok can be opened side by side only. No local model support; closed source, 7-day trial, then $19 once.
- [Carbon Forge](https://carbonforge.dev/) — Hosted source control (a web service reached over MCP, no local model involved) where each coding agent works in a lane, a set of patches over the trunk, instead of a git worktree. A patch that no longer applies is reported as a named conflict rather than merged automatically, and git history is rendered from the record and pushed to GitHub.
- [ccmanager](https://github.com/kbwo/ccmanager) — Session manager for coordinating parallel CLI agent workflows across multiple repositories.
- [Claude Squad](https://github.com/smtg-ai/claude-squad) — Terminal manager for running multiple concurrent coding agent sessions across terminal tabs.
- [cmux](https://github.com/manaflow-ai/cmux) — Ghostty-based macOS terminal designed with vertical workspaces and desktop notifications for agent fleets.
- [CoreMan](https://github.com/wxkingstar/CoreMan) — Self-hosted server and runtime daemon that runs Claude Code, Codex, OpenCode and Antigravity on your own Linux or macOS machines and lets a team work with them from Feishu (Lark) or WeCom chats, with per-session git worktrees, confirmation cards for business-system writes and sign-off before merges. Feishu has the full feature set, WeCom only basic chat and personal authorization; most docs are in Chinese. No models of its own, so local model support depends on the agent CLI you run; MIT.
- [Even](https://github.com/evenworkspace/even) — Desktop workspace for macOS, Windows and Linux that runs Claude Code, Codex and OpenCode in real terminal panes, each agent in its own git worktree, with a built-in browser the agents drive over MCP. Local models through llama.cpp; free, FSL-1.1-ALv2 (source-available).
- [Kodama](https://github.com/optimiware/kodama) — Self-hosted API-first, multi-tenant software factory (Go CLI/server, Apache-2.0) running container pipelines and AI coding agents (Claude Code, OpenCode, Codex, Pi) on rootless Podman 5 or Kubernetes Jobs, with PostgreSQL RLS, NATS JetStream, REST/MCP edges, a model gateway for cloud and local OpenAI/Anthropic-compatible endpoints, gitolite-style Git access rules, and human-in-the-loop role inbox approvals.
- [Lidnight](https://lidnight.app/en/) — Native macOS menu bar companion app (Apple Silicon, macOS 13+) for monitoring parallel Claude Code, Codex CLI, Gemini CLI, Antigravity, Kiro, and local LLM (Ollama/LM Studio GPU) runs; tracks usage limits and local tokens, keeps a closed MacBook awake only while agents work, and forwards permission prompts to your phone over an encrypted relay. Closed source; free open-lid tier, Pro $9.99 one-time (7-day / 5-run trial).
- [mcptask.online](https://mcptask.online/?language=en&utm_source=awesome-ai-coding-tools) — Hosted task queue shared by people and AI developers, with a CLI runner on your own macOS, Linux or Windows machines that drives Claude Code, Codex CLI or OpenCode and, in projects with a Git remote, opens a pull request per task. Local models through Ollama; closed source, 30-day free trial, then paid.
- [MulmoTerminal](https://github.com/receptron/mulmoterminal) — Browser-based terminal grid running parallel coding agent sessions with dedicated git worktrees per cell, backed by tmux.
- [Orca](https://github.com/stablyai/orca) — Autonomous development environment built to orchestrate and execute a fleet of parallel coding agents.
- [Orkas](https://github.com/Orkas-AI/Orkas) — Local-first desktop AI workforce coordinating specialist agents and external coding CLIs (Claude Code, Codex, OpenCode) with custom model endpoints.
- [Otdano](https://otdano.ru/?utm_source=github_mahmoud_ai_coding_tools&utm_medium=directory&utm_campaign=dec_icp1) — Web workspace and local daemon CLI (`otdano`) that coordinates teams of local AI coding agents (Claude Code, Codex, Gemini CLI, OpenCode) across a shared task board, role-based review stages, and scheduled autopilots ([CLI docs](https://otdano.ru/docs/cli?utm_source=github_mahmoud_ai_coding_tools&utm_medium=directory&utm_campaign=dec_icp1), [Claude Code team workflow](https://otdano.ru/usecases/claude-code-komanda?utm_source=github_mahmoud_ai_coding_tools&utm_medium=directory&utm_campaign=dec_icp1)). Local-model support depends on the connected CLI agent; closed source, Russian UI, free BYO local agent connection with optional paid cloud agents.
- [Paradev](https://github.com/ParadevAI/Paradev) — Open-source (MIT) parallel coding agent orchestrator for running multiple agents concurrently.
- [ProPR](https://propr.dev/) — Self-hosted web control plane (Apache-2.0) that runs coding agents in parallel with Docker and Git worktree isolation and turns GitHub issues into reviewable pull requests; the free core uses models supported by your configured agent, not a bundled local model.
- [PzzaCode](https://github.com/pzzaworks/pzza-code) - Open-source (MIT) macOS desktop app that runs 29 coding agent CLIs, including Claude Code, Codex, Gemini CLI and OpenCode, in a grid of tmux-backed terminals with git worktree tasks and remote devices over SSH. It has no models of its own; local model support depends on the agent CLI you run.
- [ruflo](https://github.com/ruvnet/ruflo) — Open-source (MIT) multi-agent swarm orchestration harness with adaptive memory, vector RAG, and native Claude Code / Codex integration.
- [Shabash](https://shaba.sh/) — Free Mac app (macOS 13 or later) that doesn't start agents: it lists the Claude Code, Codex and Cursor chats you already run, waiting ones first, gives each task a checklist, and warns when a teammate's agent changes the same files. Closed source.
- [Sqwakie](https://sqwakie.si/) — Live dashboard and peer-to-peer CLI/MCP messaging for Claude Code and Codex agents across a team's machines, with project kanbans agents can start, review, and finish. Free for 2 people; FSL-1.1-ALv2 (source-available).
- [Super Agent](https://super-agent.team/) — Desktop app for macOS and Windows that runs Claude Code or Codex across your own computers, takes tasks from a browser (including on your phone), and gives each bot its own approval level for file edits and commands. No local model support; closed source with a free plan (Pro $14.90/month).
- [Superagent](https://github.com/pungme/superagent-desktop) — Desktop app for macOS (Windows in beta) that runs Claude Code, Codex and Antigravity in parallel, each agent in its own git worktree, with one chat that splits a job across them and a built-in browser the agents drive. No built-in local model support; free, MIT.
- [TapDesk](https://wangyanshang.github.io/tapdesk/) — Native mobile (Android live on Google Play, iOS TestFlight beta), Apple Watch, and macOS companion (notarized v2.5.5 DMG) for monitoring and approving remote Claude Code and Codex CLI sessions plus zero-knowledge remote desktop control over LAN, Tailscale, or the MIT-licensed self-hosted [tapdesk-relay](https://github.com/wangyanshang/tapdesk-relay). Local LLM support depends on the coding agent CLI you run; free forever over LAN/Tailscale/self-hosted relay, optional Pro ($9.99/yr with 7-day trial or $14.99 lifetime) for managed cloud relay.
- [Unsaid](https://github.com/pzzaworks/unsaid) — Open-source (MIT) CLI that runs one prompt with several coding agents, each in its own copy of the repository, and lists the decisions the prompt left open. Local model support depends on the agent CLI you run.
- [Valo](https://getvalo.dev) — Desktop workspace that runs Claude Code, Codex and local Ollama models side by side on Windows, macOS and Linux, with per-tool permissions. Closed source with a free plan.
- [Vibe Kanban](https://github.com/BloopAI/vibe-kanban) — Kanban board dashboard to plan, dispatch, monitor, and review tasks across multiple agent CLIs.
- [Yunqi Remote Dev Desktop](https://m.mingfeng-mall.xyz/rd.html) — Hosted Windows desktop (Windows Server 2022) in the browser, one personal Windows account per user, with Claude Code, Codex, Cursor and VS Code preinstalled; run several agents side by side in separate terminal windows, and the desktop stays as you left it after you close the tab. Closed-source paid service with a 6-hour free trial, then hour packs or a monthly plan; no local LLM support.

### Model Context Protocol (MCP) Servers for Coding

- [AI K-Stock Data](https://github.com/na77tech-creator/aikstockdata) — Hosted keyless Streamable HTTP MCP server (`https://mcp.aikstockdata.com/mcp`, 12 lookup tools) and static JSON/CSV API for developers building Korean equity, disclosure-monitoring, or financial-analysis tools with coding agents; serves settled KOSPI/KOSDAQ/KONEX closing prices, minute-stamped DART filings, and periodic earnings. It is an MCP server, not a model, so local-LLM support depends on the MCP client. Free, MIT-licensed code; data is for non-commercial use with attribution (commercial redistribution not permitted).
- [BrowserTools MCP](https://github.com/AgentDeskAI/browser-tools-mcp) — Provides agents with headful/headless browser interaction, console error capture, and network inspection capabilities.
- [Buddy MCP Server](https://buddy.works/docs/ai-agents/mcp) — MCP server that lets AI agents run and control CI/CD pipelines, deploy applications to selected environments, create and manage Sandboxes, and read build logs in Buddy.Works. Available remotely as a server at `https://mcp.buddy.works/mcp` with OAuth or Personal Access Token authorization. Also available locally through `bdy mcp`. Works with local LLMs depending on the MCP client. Paid, with a 14-day trial.
- [call-me](https://github.com/radres/call-me) — Hosted remote MCP server (Streamable HTTP, plus mobile companion app) that lets a coding agent ring your phone or text you for human-in-the-loop decisions.
- [Can MCP](https://can.zeeland.studio/mcp) — Local-first infinite canvas MCP server (Web & macOS) that lets coding agents read selected cards, edit notes/docs, and generate or arrange architecture mind maps and flowcharts. Works with any MCP-compatible client and local LLMs. Free.
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) — Official Chrome DevTools MCP server enabling coding agents to inspect DOM, console logs, network requests, and browser state.
- [Cloud Alter Ego](https://cloudalterego.cafeboon.com) — Remote MCP connector that logs AI chat questions and shares rules and work history across Claude, ChatGPT, Gemini, and other MCP clients, stored as plain files in your own cloud storage. Free / freemium.
- [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) — Local code intelligence MCP server connecting code, docs, and infrastructure in a persistent graph with change-aware test selection.
- [Context7 MCP](https://github.com/upstash/context7) — Dynamic context-curation server providing real-time AST symbol definitions and semantic codebase navigation.
- [Cublet](https://github.com/Undertone0809/Cublet) — Open-source (MIT) macOS disk space analyzer and local Rust MCP server for inspecting APFS storage growth and performing explicitly authorized cleanup of rebuildable Xcode, Rust, Go, and package caches. Runs fully locally and works with Claude Code, Cursor, Codex, and local LLMs.
- [Docsy](https://github.com/getremcp/docsy-plugin) — Read-only hosted MCP for library/version lookup and source-linked developer docs; requires OAuth account sign-in.
- [Emisar](https://github.com/AndrewDryga/emisar) — Scoped infrastructure tools for coding assistants on self-hosted runners, with tool policies, approval gates, and an audit trail. Free / freemium (runner & CLI Apache-2.0; control plane BSL 1.1).
- [Filesystem & Git MCP](https://github.com/modelcontextprotocol/servers/tree/main/src/git) — Official reference MCP server enabling agents to inspect git commits, staging areas, branches, and file structures securely.
- [free-llm-api-hub-mcp](https://github.com/pacocartones/free-llm-api-hub/tree/main/packages/mcp) — Local stdio MCP server (`npx -y free-llm-api-hub-mcp@0.2.1`) that lets Claude Code, Cursor or any MCP client look up free LLM API tiers, their limits and terms, and the OpenAI-compatible base URL to configure. Free, MIT.
- [Geonode MCP Server](https://github.com/geonodecom/mcp) — Web search and content collection MCP server for documentation lookups and research; MIT-licensed server with limited keyless page extraction and a freemium API-key backend for JS rendering, crawls, and country targeting.
- [GitHub MCP Server](https://github.com/modelcontextprotocol/servers/tree/main/src/github) — Integrates GitHub issues, pull requests, repository searches, and commit reviews directly into agent reasoning loops.
- [Ironheights](https://github.com/Frank-Masciopinto/ironheights) — Local stdio MCP server and CLI (`npx -y ironheights mcp`) that lets Claude Code, Cursor or Codex check an agent skill or MCP config before installing it, returning an A–F grade with findings for prompt injection, credential reads and remote-exec installs. Rule-based and pre-1.0, so it misses many plain-language attacks. Apache-2.0.
- [Keenable MCP](https://github.com/keenableai/keenable-mcp) — Hosted MCP server (Streamable HTTP at `https://api.keenable.ai/mcp`, API key via `X-API-Key`) that gives coding agents live web search and page fetch as clean markdown for documentation lookups and research; MIT-licensed repo that also ships an `npx -y @keenable/mcp` stdio bridge. Works with local LLMs depending on the MCP client. Freemium: 100K requests/month free.
- [Kipt](https://kipt.me) — Hosted remote MCP server (`https://kipt.me/api/mcp`, Streamable HTTP, GitHub OAuth, 16 tools) that serves your prompts and agent skills, stored as files in your own GitHub repo, to Claude Code, Codex, Cursor and any MCP client. Free plan; paid plans available.
- [Kite (kite.new)](https://kite.new) — Hosted remote MCP server (`https://kite.new/api/mcp`, plugin for Claude Code, Cursor and Codex) for an agent-first design tool: coding agents read and edit the same HTML/CSS design files, components, variants and variable modes that the team edits on the canvas. It is an MCP server, not a model, so local-LLM support depends on the client. Free plan / freemium.
- [Kunavo MCP](https://github.com/cooldk/kunavo-mcp) — MIT-licensed MCP server (local stdio or Streamable HTTP) for debugging model IDs, valid resolutions, supported video durations, and asynchronous task status against a hosted API (no local LLM backend; free discovery/status lookups, prepaid inference/media generation).
- [MartLLM](https://martllm.com/docs/mcp) — Hosted remote MCP server (Streamable HTTP, Bearer key) that lets a coding agent compare what chat, image, video, music and speech models cost per call and then run the one it picks through a single OpenAI- and Anthropic-compatible endpoint. It is an MCP server, not a model, so local-LLM support depends on the client; paid with no free tier, and the read-only catalog endpoint needs no key.
- [Memory Cloud](https://www.memcloud.app/) — Hosted cloud memory shared across coding Agents such as Claude Code, Codex, and Cursor through an MCP server, so a decision or lesson saved in one Agent can be recalled in another. The client thin layer, CLI, stdio MCP server, and Agent integrations are Apache-2.0; the hosted service is closed source.
- [Mint Modeler MCP](https://mcp.mint.gg/docs) — Hosted remote Streamable HTTP MCP server (`https://mcp.mint.gg/mcp`, OAuth 2.1, official MCP Registry `gg.mint.mcp/mcp`) letting coding agents generate, inspect, and download 3D GLB assets and browse 8,500+ free CC0 1.0 3D models (pairs with MIT-licensed [mint-threejs-skills](https://github.com/mintdotgg/mint-threejs-skills)).
- [Oh My Android](https://github.com/ateymoori/oh-my-android) — Native macOS app (MIT, free) that controls the Android Emulator and adb devices from a GUI; its built-in stdio MCP server (18 tools) lets Claude Code, Codex, Cursor or VS Code see and drive the emulator. It is an MCP server, not an AI tool itself, so local-LLM support depends on the client you pair it with.
- [Postgres MCP](https://github.com/modelcontextprotocol/servers/tree/main/src/postgres) — Read-only schema inspector and query execution bridge enabling coding agents to validate database migrations and models.
- [ReMCP](https://github.com/getremcp/remcp) — Hosted OAuth MCP for terminal, file, and browser actions on explicitly paired computers; actions may change device state.
- [Seedream MCP](https://github.com/AceDataCloud/SeedreamMCP) — MCP server for turning a flattened design reference into positioned PNG layers that coding agents can reuse as UI assets. The MIT adapter uses a metered hosted API for image processing.
- [Serena](https://github.com/oraios/serena) — MCP toolkit for coding agents providing semantic symbol retrieval and code editing capabilities.
- [sqlite-graph-memory](https://github.com/tonydzi/sqlite-graph-memory) — Local stdio MCP server and CLI that lets Claude Code, Cursor or Codex recall from a markdown or Obsidian notes folder, combining vector search with hops along `[[wikilinks]]` in a single SQLite file; embeddings run locally via ONNX. MIT.
- [Zaru](https://myzaru.com/) — Hosted remote MCP gateway (Streamable HTTP, OAuth or Bearer API key) that gives Claude Code, Cursor, Windsurf, VS Code and Gemini CLI one endpoint for GitHub and Carbon Forge, with per-key tool profiles and GitHub pushes and merges held for approval in Zaru Web. An MCP server, not a model, so local-LLM support depends on the client; free plan, gateway server AGPL-3.0. Docs: https://myzaru.com/guides/one-endpoint-for-every-tool.
- [Zipline MCP](https://zipline.fast/docs/mcp) — Hosted remote MCP server (Streamable HTTP at `https://zipline.fast/mcp`, GitHub OAuth) that lets a coding agent list GitHub Actions runs on Zipline's Linux runners, read job logs, and rerun or cancel jobs. It is an MCP server, not a model, so local-LLM support depends on the client. Closed source; freemium, with 12,000 runner vCPU-minutes free per month and $0.001 per vCPU-minute after that.
- [Taskhold](https://taskhold.com/) — Hosted remote MCP server (Streamable HTTP, OAuth connect) that gives Claude Code, Cursor and Codex a shared task list: agents plan steps, report live progress and block with a question you answer from a live board. Paid ($12/month, 7-day trial); a task list, not a model, so local-LLM support depends on the client. Docs: https://taskhold.com/docs.

### Top Open-Weight Coding Models

- [Codestral](https://mistral.ai/news/codestral/) — Open-weight model specialized in code completion and fill-in-the-middle tasks with an 80-language vocabulary.
- [DeepSeek-Coder-V2](https://github.com/deepseek-ai/DeepSeek-Coder-V2) — Mixture-of-Experts code language model with 128k context length supporting 338 programming languages.
- [DeepSeek-V3 / DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-V3) — 671B Mixture-of-Experts (37B active) and reasoning foundation models matching proprietary models in code generation, multi-file reasoning, and complex refactors.
- [Devstral Small 2 (24B)](https://mistral.ai/news/devstral-2/) — 24B open-weight coding model by Mistral featuring an extended 256k token context window optimized for repo reasoning and local execution.
- [Llama-4 / CodeLlama Series](https://github.com/meta-llama/llama) — Meta's open foundation architectures specialized for code generation, instruction following, and infilling tasks.
- [Qwen2.5-Coder](https://github.com/QwenLM/Qwen2.5-Coder) — Open-source coding foundation model series (0.5B to 32B) for code generation, completion, and multi-file reasoning.
- [Qwen3-Coder Preview](https://github.com/QwenLM/Qwen3-Coder) — Agentic coding model series (including 30B MoE and 480B MoE) pre-trained for tool calling and long-context code understanding.
- [StarCoder 2](https://github.com/bigcode-project/starcoder2) — Open, transparently trained code models (3B, 7B, 15B) curated by BigCode under permissive licenses.

### Local Execution Engines (Private & Offline)

- [llama.cpp](https://github.com/ggerganov/llama.cpp) — High-performance C/C++ inference engine for quantized GGUF models with minimal hardware overhead.
- [LM Studio](https://lmstudio.ai/) — Graphical desktop application for running local GGUF models on Apple Silicon and NVIDIA GPUs.
- [Ollama](https://ollama.com/) — The easiest way to get up and running with local models via a single terminal command (`ollama run qwen2.5-coder`).
- [Outlier](https://outlier.host/) — Mac desktop app (Apple Silicon) that runs open-weight models such as Qwen locally, with a Pro coding agent that edits files and runs tests; free tier, Pro paid once.
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput, memory-efficient LLM serving engine featuring PagedAttention for production local deployments.

### Automated Testing, QA & Code Review

- [AI Change Reviewer](https://github.com/theihtishaam/ai-change-reviewer) — Free, MIT-licensed CLI that tests selected Git hunks in a clean copy and checks which omitted edits restore a passing test. It runs offline without a model, and optional local LLM support depends on the connected client.
- [AI Lint](https://ai-lint.dosaygo.com/) - Agent instruction rules and checklists for code review and engineering quality; the free edition is for personal use, with paid packs for commercial use; local model support depends on the agent.
- [agent-qa](https://vostride.com) — CLI and MCP agent for natural-language Web, Android and iOS testing, with persistent memory and validated self-improvement. Supports local models through OpenAI-compatible endpoints.
- [Akii: SEO & AI Search Optimizer](https://github.com/akii-technologies-ltd/akii-seo-ai-search-optimizer) - Free MIT-licensed Claude Code plugin for website QA. It checks broken links, redirects, crawlability, and page metadata, and can write JSON-LD to source files.
- [BriefGuard](https://briefguard.kasumi-lab.duckdns.org) — Deterministic 12-check pre-code brief checker for AI coding agents: scores a README or feature brief, returns a 0–10 verdict with line-cited evidence and plain-English fixes, and needs no login or model call.
- [Byheart](https://github.com/pzzaworks/byheart) — Open-source (MIT) CLI that tells code a coding agent looked up from code it wrote from memory, and checks the remembered imports against the installed packages. Reads agent session logs; uses no model of its own.
- [code-review-graph](https://github.com/tirth8205/code-review-graph) — Local-first code intelligence graph for MCP and CLI that builds a persistent codebase map so AI coding tools read only relevant context during reviews.
- [CodeRabbit](https://coderabbit.ai/) — AI-driven pull request reviewer providing line-by-line feedback, sequence diagrams, and security vulnerability checks.
- [Cover-Agent](https://github.com/Codium-ai/cover-agent) — Open-source generative testing tool that iteratively generates unit tests until target coverage is met.
- [Depot Review Agents](https://depot.dev/docs/review-agents/overview) — Paid hosted service that reviews GitHub code changes using instructions you write; agents can run builds and tests in a sandbox before reporting findings. Uses hosted GPT and Claude models, not local LLMs.
- [Enhanciar](https://enhanciar.in) — Paid web app that reviews GitHub pull requests with the whole codebase as context, and answers code questions with source links over a hosted MCP server. Uses your own AI key.
- [Keploy](https://github.com/keploy/keploy) — Open-source zero-code test generator that captures real network calls and creates automated regression test suites.
- [Qodo (CodiumAI)](https://www.qodo.ai/) — Comprehensive code integrity platform analyzing PRs, writing regression tests, and enforcing code standards.
- [Semgrep Assistant](https://semgrep.dev/) — Combines deterministic static analysis (AST rules) with LLM explanations to eliminate false-positive security findings.
- [SuperDiffs](https://www.superdiffs.com/) — Hosted GitHub App that reviews pull requests and comments only when it can name a concrete way the code fails, with a second AI pass checking each finding first. Free for public open-source repos; free tier and paid Team plan for private repos; no local model support.
- [Trodden](https://github.com/pzzaworks/trodden) — Open-source (MIT) CLI that reads coding agent session logs, finds the files agents looked for and never found, and writes signs to the real ones into the agent's instruction file. Uses no model of its own.
- [ward](https://github.com/whereisdw/ward) — Open-source (MIT) read-only Rust CLI that audits local Claude Code and Codex session logs for secret-file access, leaked secrets, destructive commands, and network calls. Runs locally with zero network calls and no model of its own.

### Autonomous Software Engineers (SWE-bench)

- [Automatio](https://automatio.ai/) — Hosted web app (closed source, cloud models, no local LLM support): an AI agent that writes and runs code, does research in a real browser and returns the result. Free to start, paid plans.
- [OpenHands](https://github.com/All-Hands-AI/OpenHands) — Autonomous software development agent capable of writing code, browsing the web, and running dockerized execution sandboxes.
- [Orbi](https://orbi.build/) — Self-hosted CLI orchestrator built on the Pi coding agent that picks up labeled GitHub Issues in isolated git worktrees, runs a separate review session against acceptance criteria, merges once CI passes, and publishes tagged releases. Supports local models (Ollama, vLLM, llama.cpp) and cloud providers via OpenAI-compatible APIs; dual-licensed under AGPL-3.0 or the Sustainable Use License, with a hosted cloud option.
- [SWE-agent](https://github.com/princeton-nlp/SWE-agent) — Open-source agent developed by Princeton that resolves real GitHub issues on the SWE-bench benchmark using an Agent-Computer Interface (ACI).

<!-- CATALOG_END -->

---

## Documentation & Deep Dives

- [🎯 Tool Decision Matrix (Which Tool for Which Job)](docs/TOOL_DECISION_MATRIX.md) — Comprehensive archetype comparison (IDE vs CLI vs Async vs Local) with licensing, pricing, and suitability.
- [💻 Hardware & VRAM Sizing Guide](docs/HARDWARE_GUIDE.md) — Exact mathematical VRAM formulas, GPU tiers (8GB to 32GB+), quantization tables, and offline recipes.
- [🛠️ Maintainer Setup & Daily Workflow](docs/MAINTAINER_SETUP.md) — Opinionated notes on editor choices, terminal agent pairing, and local model orchestration.
- [📋 Agent Context Templates](docs/AGENT_CONTEXT_TEMPLATES.md) — Production-ready AGENTS.md, CLAUDE.md, and Cursor rules templates.
- [📊 Benchmarks & Architecture](docs/BENCHMARKS.md) — Official SWE-bench Verified leaderboard, agent architecture, and AST PageRank.
- [❓ Frequently Asked Questions](docs/FAQ.md) — Common questions, cost strategies, and local LLM guidance.
- [📖 Seminal Academic Papers & Citations](docs/RESEARCH_PAPERS.md) — Foundational literature in code LLMs and BibTeX entries.
- [🛡️ Security Best Practices](docs/SECURITY_BEST_PRACTICES.md) — Sandboxed execution and token credential protection.
- [📖 Technical Glossary](docs/GLOSSARY.md) — Definitions for AST, FIM, Repo-Maps, and ACI.
- [💡 Prompting Guide](docs/PROMPT_GUIDE.md) — 3-part prompt formulas for features and debugging.

---

## Changelog

See [docs/CHANGELOG.md](docs/CHANGELOG.md) for recently added and removed tools, schema updates, and catalog revision history.

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on suggesting or adding tools. Every entry must have a valid URL, neutral factual description, and clear license/pricing terms.
