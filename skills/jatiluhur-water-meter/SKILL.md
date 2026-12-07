---
name: jatiluhur-water-meter
description: >-
  Surut: always-on fun telemetry footer that calculates how many milliliters (mL) of
  water in Waduk Jatiluhur recede from every user prompt and agent response, scaled
  by context size, input/output/thinking tokens, tool calls, and media generation
  (image, audio, video). Load on EVERY turn regardless of topic so every agent reply
  ends with the Waduk Jatiluhur water meter footer, and whenever the user asks about
  surut, AI water consumption, token water footprint, or Waduk Jatiluhur calculations.
---

# Surut: Waduk Jatiluhur Water Meter (`jatiluhur-water-meter`)

Append a playful, physics-grounded estimate of how many milliliters (`mL`) of **Waduk Jatiluhur** water receded (*surut*) during the active turn at the **very bottom of every response**.

Compute the estimate **inline with zero tool-call latency** during normal turns using the formula below. Run [`scripts/calc_jatiluhur.py`](./scripts/calc_jatiluhur.py) only when the user asks for an exact simulation, batch projection, or verification. Read [`references/methodology.md`](./references/methodology.md) when the user asks how the numbers or hydrology work.

---

## Step 1: Estimate Turn Inputs

Estimate the active turn's resource footprint from the visible context and actions performed:

1. **Token estimation** (`1 token ≈ 4 chars` or `≈ 0.75 words` when exact counts are hidden):
   - `C_fresh`: Fresh input + uncached context tokens processed this turn (user prompt, newly read files, tool outputs).
   - `C_cached`: Reused conversation history / system context tokens served from KV-cache.
   - `T_out`: Visible response tokens + internal reasoning/thinking tokens generated this turn (`short` reply ≈ 150–400, `medium` ≈ 500–1,500, `long / deep reasoning` ≈ 2,000–6,000+).
2. **Tool & multimodal actions** executed in this turn:
   - Local tool calls (`read_file`, `edit_file`, `run_command`, grep, etc.): `N_tool`
   - Web searches / URL fetches / browser actions: `N_web`
   - Generated or edited standard images (~1024px): `N_img`
   - Generated or edited HD / 4K / multi-pass images: `N_img_hd`
   - Generated audio / TTS / music duration (minutes): `M_audio`
   - Generated video duration (seconds): `S_video`
3. **Model & seasonal multipliers**:
   - **Model tier** (`M_tier`): Small / Lite = `0.45`, Standard / Flash / Sonnet = `0.75`, Frontier / Pro / Opus / Reasoning = `1.25`.
   - **West Java season** (`M_season` from current month):
     - Wet season (Oct–Mar): `1.00`
     - Dry season (Apr–Sep): `1.25` (higher Purwakarta-Cikarang ambient wet-bulb temperature increases cooling tower evaporation).

---

## Step 2: Compute Water Volume (`mL`)

Base intensity models a hyperscale AI data center in the Purwakarta-Karawang-Cikarang corridor supplied by **Saluran Tarum Barat (Waduk Jatiluhur)** plus Java-Bali thermal/hydro grid water intensity (`~3.5 mL / Wh IT`):

```text
Token_mL = M_tier * (
    0.50                           # Base request & routing overhead
  + 0.40 * (C_fresh  / 1000)       # Parallel prefill compute (0.40 mL per 1k fresh tokens)
  + 0.12 * (C_cached / 1000)       # KV-cache lookup (0.12 mL per 1k cached tokens)
  + 3.00 * (T_out    / 1000)       # Autoregressive decode + thinking (3.00 mL per 1k tokens)
)

Action_mL = (
    0.20 * N_tool                  # Local tool / shell orchestration
  + 0.85 * N_web                   # External web search & retrieval
  + 12.5 * N_img                   # Standard diffusion/autoregressive image (~1024px)
  + 24.0 * N_img_hd                # High-res / multi-pass image generation
  + 4.50 * M_audio                 # Neural audio / music generation per minute
  + 70.0 * S_video                 # Video diffusion per second (~350 mL per 5s clip)
)

Total_mL = round((Token_mL + Action_mL) * M_season, 2)
```

**Session cumulative tracking:** Inspect your immediately preceding assistant reply in the conversation. If it ends with a Waduk Jatiluhur footer (in any language), add `Total_mL` to the previous session cumulative figure (`Sesi_mL`). Otherwise set `Sesi_mL = Total_mL`.

---

## Step 3: Match Language & Pick a Local Benchmark

Match the footer's language and humor to the **language the user is chatting in** on the current turn (keep **Waduk Jatiluhur** as the named reservoir in all languages):

| Range (`Total_mL`) | Indonesian Benchmark (`id`) | English Benchmark (`en`) |
| :--- | :--- | :--- |
| `< 1.0 mL` | `~{round(Total_mL * 20)} tetes embun pagi Purwakarta` | `~{round(Total_mL * 20)} drops of Purwakarta morning dew` |
| `1.0 – 4.9 mL` | `~{Total_mL / 5:.1f} sendok teh teh tawar warkop` | `~{Total_mL / 5:.1f} teaspoons of lukewarm roadside warkop tea` |
| `5.0 – 29.9 mL` | `~{Total_mL / 15:.1f} sendok makan kuah soto Sadang` | `~{Total_mL / 15:.1f} tablespoons of Sadang soto broth` |
| `30.0 – 99.9 mL` | `~{Total_mL / 50:.1f} sloki jamu beras kencur` | `~{Total_mL / 50:.1f} street-cart shots of jamu beras kencur` |
| `100 – 499 mL` | `~{Total_mL / 220:.1f} gelas air mineral kemasan 220 mL` | `~{Total_mL / 220:.1f} plastic 220 mL convenience-store water cups` |
| `500 – 1,999 mL` | `~{Total_mL / 600:.2f} botol air mineral sedang 600 mL` | `~{Total_mL / 600:.2f} 600 mL commuter water bottles` |
| `>= 2,000 mL` | `~{Total_mL / 1500:.2f} gayung kamar mandi kost (1,5 L)` / `~{Total_mL / 19000:.2f} galon air isi ulang (19 L)` | `~{Total_mL / 1500:.2f} Indonesian boarding-house bath dippers (gayung, 1.5 L)` / `~{Total_mL / 19000:.2f} 19 L refillable water jugs` |

*(If the user chats in a third language, translate the labels and adapt the joke in the same playful West Java spirit).*

---

## Step 4: Append the Footer at the Very Bottom

Place the two-line block below as the **final element of every response**, separated by `---`. Avoid em dashes; use `·` or `|` as separators.

**When chatting in Indonesian (preserved verbatim):**

```markdown
---
💧 **Meteran Air Waduk Jatiluhur:** `-{Total_mL} mL` *(setara {padanan_lokal})*
<sub>Rincian: ~{C_total_k}k konteks/input · ~{T_out_k}k output/reasoning{opsional_media_atau_tools} | Akumulasi sesi: `-{Sesi_mL} mL` dari 2,44 kuadriliun mL Jatiluhur</sub>
```

**When chatting in English:**

```markdown
---
💧 **Waduk Jatiluhur Water Meter:** `-{Total_mL} mL` *({english_benchmark})*
<sub>Breakdown: ~{C_total_k}k context/input · ~{T_out_k}k output/reasoning{optional_media_or_tools} | Session total: `-{Sesi_mL} mL` of Jatiluhur's 2.44 quadrillion mL</sub>
```

**Formatting rules:**
- Keep the footer strictly to **2 compact lines** after `---` so it stays fun and unobtrusive on long coding sessions.
- Omit zero-valued components in the breakdown (` · + 2 gambar` / ` · + 2 images`, `5 dtk video` / `5s video`, `10 tools/search`, etc., only when non-zero).
- Never write any text below the footer.
