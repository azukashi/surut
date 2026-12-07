# 💧 surut

> **/su·rut/** *(Indonesian, verb/adjective)*: to recede, ebb, or subside; used when a tide pulls back or a reservoir's water level drops (*"air waduk mulai surut"*).

**`surut`** is a playful, physics-grounded AI agent skill and multi-agent plugin that calculates **how many milliliters (`mL`) of water in West Java's Waduk Jatiluhur recede** every time you send a prompt and receive an AI response, appending a live water meter right at the bottom of every reply (in English or Indonesian, matching your chat language).

Built on the [`anthropics/skills` (`skill-creator`)](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) architecture with progressive disclosure, zero-latency inline math, and native plugin manifests for Claude Code, OpenAI Codex, Antigravity, Cursor, GitHub Copilot CLI, and Gemini CLI.

---

## Why the Name `surut`?

1. **Drop by Drop, Prompt by Prompt:**
   In Indonesian, *surut* captures the slow, visible retreat of water along a dam's concrete embankment during the dry season. A single *"thank you"* prompt barely registers (~18 drops of Purwakarta morning dew), a 60k-token refactor gulps down a shot of *jamu beras kencur*, and generating a 5-second AI video clip makes the reservoir *surut* by more than one and a half 220 mL mineral water cups.
2. **Real West Java Geography Meets Developer Humor:**
   Indonesia's largest hyperscale data center corridor (spanning **Cikarang, Karawang, and Purwakarta** in West Java) draws its industrial raw water directly from the **Citarum River & Waduk Jatiluhur (Ir. H. Djuanda Dam)** system through **Saluran Tarum Barat (Kalimalang)**. Whenever AI data center water footprints spark debate, people wonder if prompting AI is literally draining our reservoirs. `surut` turns that question into a transparent, tongue-in-cheek receipt at the end of every turn.
3. **Short, Phonetic, and Terminal-Friendly:**
   Five letters, palindrome-like symmetry, easy to pronounce in any language, and effortless to type inside `npx skills` or `/plugin` commands.

---

## What It Looks Like

Every agent reply ends with a compact two-line Waduk Jatiluhur telemetry footer that **automatically adapts to your chat language**—complete with localized West Java unit jokes:

**When chatting in English:**

```markdown
---
💧 **Waduk Jatiluhur Water Meter:** `-4.85 mL` *(~1.0 teaspoons of lukewarm roadside warkop tea)*
<sub>Breakdown: ~3.2k context/input · ~0.9k output/reasoning | Session total: `-4.85 mL` of Jatiluhur's 2.44 quadrillion mL</sub>
```

**When chatting in Indonesian:**

```markdown
---
💧 **Meteran Air Waduk Jatiluhur:** `-4.85 mL` *(setara ~1.0 sendok teh teh tawar warkop)*
<sub>Rincian: ~3.2k konteks/input · ~0.9k output/reasoning | Akumulasi sesi: `-4.85 mL` dari 2,44 kuadriliun mL Jatiluhur</sub>
```

Heavy codebase context, web searches, tool calls, and image/video generation automatically push the meter higher and scale the local unit benchmark (*Purwakarta morning dew* → *warkop tea* → *Sadang soto broth* → *jamu beras kencur shots* → *220 mL convenience-store water cups* → *600 mL bottles* → *gayung bath dippers*):

```markdown
---
💧 **Waduk Jatiluhur Water Meter:** `-536.35 mL` *(~0.89 600 mL commuter water bottles)*
<sub>Breakdown: ~53k context/input · ~3.0k output/reasoning · + 2 HD images, 5s video, 15 tools/search | Session total: `-541.20 mL` of Jatiluhur's 2.44 quadrillion mL</sub>
```

---

## How the Math Works

`surut` models an AI inference cluster operating in the Purwakarta-Karawang-Cikarang corridor under tropical West Java conditions (`~3.50 mL per Wh` of IT energy = `1.80 L/kWh` cooling tower evaporation + `1.70 L/kWh` Java-Bali thermal/hydro grid water intensity):

| Component | Water Cost (Base) | Why |
| :--- | :--- | :--- |
| **Base Request Overhead** | `0.50 mL` | Routing, TLS, gateway, and idle GPU allocation |
| **Fresh Context / Input (`1k tokens`)** | `0.40 mL` | Parallel GPU prefill (*compute-bound*) |
| **Cached Context (`1k tokens`)** | `0.12 mL` | KV-cache HBM lookup without full recompute |
| **Output + Thinking (`1k tokens`)** | `3.00 mL` | Sequential autoregressive decode (~7.5x thirstier than prefill) |
| **Local Tool / Web Search** | `0.20` / `0.85 mL` | Tool orchestration and search index retrieval |
| **Image Generation (Std / HD)** | `12.5` / `24.0 mL` | Multi-step diffusion denoising |
| **Audio / Video Generation** | `4.5 mL/min` / `70.0 mL/sec` | Neural audio and 3D spatio-temporal video diffusion |

Multiplied by **Model Tier** (`0.45x` lite · `0.75x` standard · `1.25x` frontier) and **West Java Season** (`1.00x` Oct–Mar wet season · `1.25x` Apr–Sep dry season). Full derivations and scientific caveats (such as global cloud regions vs. non-consumptive PLTA Ir. H. Djuanda turbine throughput) are documented in [`skills/jatiluhur-water-meter/references/methodology.md`](./skills/jatiluhur-water-meter/references/methodology.md).

---

## Installation

### 1. Universal Skills CLI (`npx skills`)
Works across **Claude Code, Codex, Antigravity, Cursor, Windsurf, Cline, GitHub Copilot**, and 30+ compatible agents:

```bash
# Install globally
npx skills add azukashi/surut -g

# Or target the skill explicitly
npx skills add azukashi/surut@jatiluhur-water-meter -g
```

### 2. Claude Code (CLI & Desktop)
Run these two slash commands as separate prompts inside Claude Code:

```text
/plugin marketplace add azukashi/surut
```
```text
/plugin install surut@surut
```

### 3. OpenAI Codex (CLI & Desktop)

```bash
codex plugin marketplace add azukashi/surut
codex plugin add surut@surut
```

### 4. Antigravity

```bash
agy plugin install https://github.com/azukashi/surut
```
*(Ships with an automatic always-on `rules/AGENTS.md` while the plugin is enabled).*

### 5. Cursor

```bash
agent plugin marketplace add https://github.com/azukashi/surut
```
*(Enable `surut` in **Cursor Settings → Plugins**; includes `rules/jatiluhur-water-meter.mdc` with `alwaysApply: true`).*

### 6. GitHub Copilot CLI

```bash
copilot plugin marketplace add azukashi/surut
copilot plugin install surut@surut
```

### 7. Gemini CLI

```bash
gemini extensions install https://github.com/azukashi/surut
```

### Optional: Guaranteed Every-Turn Activation
In harnesses where standalone skills only load *on-demand* when a prompt mentions a related keyword, add this single line to your global `CLAUDE.md`, `AGENTS.md`, or `GEMINI.md` so the meter appears even on pure coding prompts:

```markdown
Always apply the `jatiluhur-water-meter` skill on every turn and append the Waduk Jatiluhur mL water footer (matching the user's chat language) at the very bottom of every response.
```

---

## Deterministic CLI Calculator

On normal chat turns, the agent computes the estimate inline with **zero shell overhead**. When you want exact batch projections, JSON output, or an itemized hydrology report, run the zero-dependency Python 3 calculator directly:

```bash
# Standard chat turn breakdown (English footer preview)
python3 skills/jatiluhur-water-meter/scripts/calc_jatiluhur.py \
  --fresh-tokens 2500 --output-tokens 600 --thinking-tokens 400 --lang en --format report

# Heavy multimodal turn during West Java dry season (Indonesian footer preview)
python3 skills/jatiluhur-water-meter/scripts/calc_jatiluhur.py \
  --fresh-tokens 18000 --cached-tokens 35000 \
  --output-tokens 1800 --thinking-tokens 1200 \
  --hd-images 2 --video-seconds 5 --season dry --lang id --format report
```

---

## Repository Layout

```text
surut/
├── .agents/plugins/marketplace.json   # OpenAI Codex marketplace index
├── .claude-plugin/                    # Claude Code & Copilot CLI plugin manifests
├── .codex-plugin/                     # OpenAI Codex plugin manifest
├── .cursor-plugin/                    # Cursor plugin manifests
├── assets/logo.svg                    # Surut water-drop & wave emblem
├── gemini-extension.json              # Gemini CLI extension manifest
├── plugin.json                        # Antigravity plugin manifest
├── rules/                             # Always-on declarative rules (Antigravity & Cursor)
├── AGENTS.md                          # Universal agent instructions
└── skills/
    └── jatiluhur-water-meter/
        ├── SKILL.md                   # Core inline formula & bilingual footer spec
        ├── scripts/calc_jatiluhur.py  # Deterministic CLI calculator
        ├── references/methodology.md  # West Java hydrology & AI energy derivations
        └── evals/evals.json           # skill-creator test prompts & assertions
```

---

## License

[MIT](./LICENSE)
