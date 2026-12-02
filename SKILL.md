---
name: ai-agent-ecosystem-research
description: "2026 AI agent ecosystem: skills, memory, frameworks, coding."
version: 0.1.0
author: Renel (renel), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [ai, agents, skills, memory, frameworks, coding, research]
---

# AI Agent Ecosystem (2026) — Recurrent Skill

## When to Use
Use this skill whenever the user asks about:
- Agents, skills, memory, frameworks, coding agents, MCP/A2A extensions, or
  multi-model routing.
- A quick cross-check before citing 2026 leaderboard numbers.

## Sources (wider research 2026-12-02)
- Diagrid, 17 AI agent frameworks comparison (2026).
- Openlayer, Multi-Agent System Architecture Comparison (Nov 2026).
- Anthropic, Donating Agent Skills to AAIF (Oct 22, 2026).
- agentskills.io spec/showcase (mid-2026: 46+ products).
- SWE-bench / Terminal-Bench 2.1 scoreboards (2026).
- Memory landscape: MadMech, Atlan, Baeseokjae, arxiv MAGMA (2026).

## 1. Agent core
ReAct loop: Thought -> Action -> Observation -> repeat. Components: LLM reasoning
engine -> Agent runtime (tool registry, memory, planner, executor) -> External
integrations (vector DBs, knowledge graphs, REST/GraphQL, filesystems).
Taxonomy: Terminal-native (Pi, Claude Code, Gemini CLI), IDE-integrated
(Cursor, Copilot), Platform-native (Letta, Zep, Mem0), Enterprise (MS Agent
Framework, Factory), Specialized (OpenClaw, Firebender).

## 2. Agent Skills open standard
Open standard at agentskills.io (2025-12-18); donated to AAIF/Linux Foundation
(2026-10-22). 70+ platforms; ~1M skills, ~280M installed. Format: SKILL.md
(YAML frontmatter + Markdown); optional scripts, references, assets.
Three-tier progressive disclosure: catalog (~100 tok) -> instructions (<5K) ->
resources. Paths: .claude/skills, .cursor/skills, .github/skills, .gemini/skills,
.opencode/skills, .agents/skills (Codex/Gemini cross-tool). 46+ showcase
products (Goose, Amp, Factory, Roo, Kiro, Junie, Trae, OpenHands, Letta,
Databricks, Snowflake, Pulumi, Hermes Agent, OpenClaw). Pi implements it.

## 3. Memory systems
Hybrids win: vectors (breadth) + knowledge graphs (depth) + temporal tracking.
MAGMA: four orthogonal graphs (semantic, temporal, causal, entity). Key players:
Mem0 (vector+graph+KV, 48K stars, LongMemEval 49%); Zep/Graphiti (temporal KG,
63.8%); Letta (OS-tiered); Hindsight (multi-strategy+synthesis, 91.4%);
Cognee (KG+vector, HotPotQA 0.93); MemMachine (ground truth, 80% fewer tokens).
Benchmarks: LoCoMo, LongMemEval, MemoryArena, MemoryAgentBench.

## 4. Frameworks
Python: LangGraph (state graphs), CrewAI, AG2, LlamaIndex, PydanticAI. TS: Mastra,
Vercel AI SDK, LangChain. Polyglot/enterprise: MS Agent Framework (1.0 Apr 2026),
Google ADK (5 langs), AWS Strands, OpenAI/Claude Agent SDKs, IBM BeeAI (A2A-native),
Dapr Agents. Rule: programming model -> language -> ecosystem -> state/observability
-> multi-agent. A2A is the new cross-org threshold; MCP commoditizes tools.

## 5. Coding agents (2026)
- SWE-bench Verified: Claude Opus 4.8 (88.6%), Gemini 3.1 Pro (80.6%), Claude 4.6
  (80.8%), GPT-5.2 (80.0%), MiniMax M2.5 (80.2%).
- Terminal-Bench 2.1: GPT-5.5/Codex (83.4%).
- CLI-native: Claude Code, Codex, Gemini CLI, Aider, Cline, OpenCode.
- IDE-native: Cursor, Windsurf, Copilot, Gemini Code Assist.
- Prices: Gemini free (1K req/day); OpenCode BYOK 75+ providers; Claude ~$20,
  Codex $8-20, Copilot ~$10, Cursor $20/mo.
- Senior combo: Cursor Pro + Claude Code + Copilot (~$50/mo).

## 6. Extensions / SDKs
- MCP ("LSP for AI"): stdio or Streamable HTTP; resources/tools/prompts/
  sampling/roots/elicitation.
- Pi Extensions vs MCP: Pi-specific (TUI, TS) vs cross-platform JSON-RPC.
- A2A: agent-to-agent protocol (Google); complementary to MCP.

## 7. Multi-model routing
Seenos pattern: classify complexity/type/quality tier -> model matrix + fallback
chain. Outcomes: 40-60% quality gain, 50-70% cost cut, 99.9% availability.

## 8. Recommendations
- Reliability -> LangGraph + LangChain. Multi-agent -> CrewAI. RAG -> LlamaIndex.
- TS shop -> Mastra. MS ecosystem -> Agent Framework.
- Dev: Cursor Pro + Claude Code + Pi. Teams: Copilot + LangChain + MCP.
- Research: memory stacks (MemMachine/Zep/Letta); SWE-bench/LoCoMo/LongMemEval.

## How to use this skill
- Tap the matching section. Cross-check numbers against cited sources before
  deliverables (several 2026 leaderboards shifted between sources).
- Full detail remains in references/8-area-research.md.
