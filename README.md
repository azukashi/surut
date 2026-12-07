# surut

`/su·rut/` *(Indonesian)*: to recede or subside, usually said of a tide pulling back or a reservoir dropping during the dry season (*air waduk mulai surut*).

`surut` is an AI agent skill and plugin that estimates how many milliliters (`mL`) of water in West Java's Waduk Jatiluhur recede after every prompt you send and every reply your agent writes. It places a two-line receipt at the bottom of each response in the same language you use to chat.

## Why surut

Indonesia's main hyperscale data center corridor runs through Cikarang, Karawang, and Purwakarta in West Java. Industrial estates along that stretch draw raw surface water from the Citarum River and Waduk Jatiluhur (Ir. H. Djuanda Dam) through the Saluran Tarum Barat canal. Whenever a new AI data center breaks ground near Purwakarta, residents and environmental groups ask whether server cooling will compete with downstream rice paddies and municipal tap water.

We built `surut` as a joke backed by real arithmetic. A quick "thanks" barely registers at around 18 drops of Purwakarta morning dew. Refactoring a 60k-token file costs a street-cart shot of *jamu beras kencur*, and a 5-second AI video clip takes more than one and a half 220 mL convenience-store water cups. At five letters, `surut` is also short enough that you will not mistype it in a terminal.

## Sample output

When you chat in English, the receipt and its West Java unit benchmark appear in English:

```markdown
---
💧 **Waduk Jatiluhur Water Meter:** `-5.62 mL` *(~0.4 tablespoons of Sadang soto broth)*
<sub>Breakdown: ~2.5k context/input · ~1.0k output/reasoning | Session total: `-5.62 mL` of Jatiluhur's 2.44 quadrillion mL</sub>
```

When you chat in Indonesian, it switches back to *warkop* and *jamu* units:

```markdown
---
💧 **Meteran Air Waduk Jatiluhur:** `-4.85 mL` *(setara ~1.0 sendok teh teh tawar warkop)*
<sub>Rincian: ~3.2k konteks/input · ~700 output/reasoning | Akumulasi sesi: `-4.85 mL` dari 2,44 kuadriliun mL Jatiluhur</sub>
```

Larger context windows, tool calls, web searches, and media generation push the meter up through bigger local containers, starting at Purwakarta dew drops and *soto Sadang* spoons before reaching 600 mL commuter bottles and 1.5 L boarding-house bath dippers (*gayung*):

```markdown
---
💧 **Waduk Jatiluhur Water Meter:** `-536.35 mL` *(~0.89 600 mL commuter water bottles)*
<sub>Breakdown: ~53k context/input · ~3.0k output/reasoning · + 2 HD images, 5s video, 15 tools/search | Session total: `-541.20 mL` of Jatiluhur's 2.44 quadrillion mL</sub>
```

## How the estimate works

The formula models an inference cluster in the Purwakarta-Karawang-Cikarang corridor under tropical West Java conditions: `1.80 L/kWh` for evaporative cooling towers (`PUE 1.45`) plus `1.70 L/kWh` for Java-Bali thermal and hydro grid generation, giving `3.50 mL per Wh` of IT energy.

| Workload component | Base water cost | Technical reason |
| :--- | :--- | :--- |
| Request overhead | `0.50 mL` | Routing, TLS, gateway, and idle GPU allocation |
| Fresh context or input (`1k tokens`) | `0.40 mL` | Parallel GPU prefill (compute-bound) |
| Cached context (`1k tokens`) | `0.12 mL` | KV-cache HBM read without full attention recompute |
| Output and thinking (`1k tokens`) | `3.00 mL` | Sequential autoregressive decode (~7.5x prefill energy) |
| Local tool call / web search | `0.20` / `0.85 mL` | Subprocess round-trip and search index retrieval |
| Image generation (standard / HD) | `12.5` / `24.0 mL` | Multi-step diffusion denoising |
| Audio / video generation | `4.5 mL/min` / `70.0 mL/sec` | Neural audio synthesis and 3D video diffusion |

The agent multiplies that base by model tier (`0.45x` lite, `0.75x` standard, `1.25x` frontier) and West Java season (`1.00x` October to March wet season, `1.25x` April to September dry season). Most frontier models answer from US, Singapore, or Japanese cloud regions rather than Purwakarta; see [methodology.md](./skills/jatiluhur-water-meter/references/methodology.md) for the full derivation, reservoir capacity figures (`2.44 billion m³` managed by Perum Jasa Tirta II), and why `surut` excludes non-consumptive water passing through PLTA Ir. H. Djuanda's turbines.

## Install

### Skills CLI (`npx skills`)

Installs `skills/jatiluhur-water-meter/SKILL.md` for agents that read the open Agent Skills directory layout:

```bash
npx skills add azukashi/surut -g
```

To target the skill by name:

```bash
npx skills add azukashi/surut@jatiluhur-water-meter -g
```

### Claude Code

Run these two slash commands as separate prompts in Claude Code CLI or Desktop:

```text
/plugin marketplace add azukashi/surut
```
```text
/plugin install surut@surut
```

### OpenAI Codex

Works in both Codex CLI and the Codex desktop app:

```bash
codex plugin marketplace add azukashi/surut
codex plugin add surut@surut
```

### Antigravity

```bash
agy plugin install https://github.com/azukashi/surut
```

Antigravity loads `rules/AGENTS.md` automatically while the plugin is enabled, so the footer runs on every turn without extra setup.

### Cursor

```bash
agent plugin marketplace add https://github.com/azukashi/surut
```

Enable `surut` under Cursor Settings > Plugins. The bundle includes `rules/jatiluhur-water-meter.mdc` with `alwaysApply: true`.

### GitHub Copilot CLI

```bash
copilot plugin marketplace add azukashi/surut
copilot plugin install surut@surut
```

### Gemini CLI

```bash
gemini extensions install https://github.com/azukashi/surut
```

### Pinning every-turn activation

Some harnesses load standalone skills only when a prompt matches keywords in the skill description. If your agent skips the meter during ordinary coding tasks, add this line to your global `CLAUDE.md`, `AGENTS.md`, or `GEMINI.md`:

```markdown
Always apply the `jatiluhur-water-meter` skill on every turn and append the Waduk Jatiluhur mL water footer (matching the user's chat language) at the very bottom of every response.
```

## CLI calculator

During normal chat turns, the agent runs the math inline so it does not spawn a shell process just to multiply tokens. When you want an itemized report, batch simulation, or JSON output, run [calc_jatiluhur.py](./skills/jatiluhur-water-meter/scripts/calc_jatiluhur.py) with Python 3:

```bash
# Single chat turn in English
python3 skills/jatiluhur-water-meter/scripts/calc_jatiluhur.py \
  --fresh-tokens 2500 --output-tokens 600 --thinking-tokens 400 --lang en --format report

# Multimodal turn during West Java's dry season in Indonesian
python3 skills/jatiluhur-water-meter/scripts/calc_jatiluhur.py \
  --fresh-tokens 18000 --cached-tokens 35000 \
  --output-tokens 1800 --thinking-tokens 1200 \
  --hd-images 2 --video-seconds 5 --season dry --lang id --format report
```

## Repository layout

```text
surut/
├── .agents/plugins/marketplace.json   # OpenAI Codex marketplace index
├── .claude-plugin/                    # Claude Code and Copilot CLI manifests
├── .codex-plugin/                     # OpenAI Codex plugin manifest
├── .cursor-plugin/                    # Cursor plugin manifests
├── assets/logo.svg                    # Surut water-drop emblem
├── gemini-extension.json              # Gemini CLI extension manifest
├── plugin.json                        # Antigravity plugin manifest
├── rules/                             # Declarative rules for Antigravity and Cursor
├── AGENTS.md                          # Workspace agent instructions
└── skills/
    └── jatiluhur-water-meter/
        ├── SKILL.md                   # Core inline formula and bilingual footer spec
        ├── scripts/calc_jatiluhur.py  # Python 3 CLI calculator
        ├── references/methodology.md  # West Java hydrology and energy derivations
        └── evals/evals.json           # skill-creator test prompts and assertions
```

## License

[MIT](./LICENSE)
