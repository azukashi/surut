# Waduk Jatiluhur AI Water Footprint Methodology

This document explains the physics, West Java hydrology, and engineering assumptions (plus the tongue-in-cheek humor) behind `jatiluhur-water-meter`. Read this reference when the user asks *"Where do the mL numbers come from?"*, *"How accurate is this?"*, or wants to audit the math.

---

## 1. Why Waduk Jatiluhur? (Real Geographic Context)

While this skill is built for fun, choosing **Waduk Jatiluhur** is grounded in real Indonesian infrastructure:

1. **Primary Raw Water Artery for Indonesia's Data Center Corridor:**
   Indonesia's largest hyperscale data center cluster sits along the **Cikarang (Bekasi), Karawang, and Purwakarta** industrial corridor in West Java. Industrial estates across this corridor draw surface raw water directly from the **Citarum River & Waduk Jatiluhur (Ir. H. Djuanda Dam)** system via **Saluran Tarum Barat (Kalimalang)**, operated by Perum Jasa Tirta II.
2. **Waduk Jatiluhur Specifications:**
   - **Location:** Purwakarta, West Java, Indonesia
   - **Total Storage Capacity:** ~2.44 billion $\text{m}^3$ = $2.44 \times 10^{12}$ liters = **$2.44 \times 10^{15}\text{ mL}$** (2.44 quadrillion milliliters / *2,44 kuadriliun mL*)
   - **Surface Area:** ~83 $\text{km}^2$
   - **PLTA Ir. H. Djuanda Hydroelectric Capacity:** 187.5 MW (6 Francis turbines)

---

## 2. Converting AI Compute Energy to Water Volume (`mL / Wh`)

An AI inference request's water footprint combines two scopes (adapted from Li et al., *"Making AI Less 'Thirsty'"*, and IEA / Uptime Institute metrics calibrated to tropical West Java):

1. **On-Site Data Center Cooling / Scope 1 (`WUE_site`):**
   In West Java's warm, humid climate (daytime ambient 30–34°C), evaporative cooling towers and blowdown consume roughly **1.80 L / kWh of IT energy** (assuming tropical `PUE ≈ 1.45`).
2. **Off-Site Grid Electricity Generation / Scope 2 (`EWIF`):**
   The Java-Bali power grid is dominated by thermal steam/gas plants (PLTU/PLTGU) that evaporate condenser cooling water, alongside reservoir surface evaporation across the Citarum hydro cascade (Saguling, Cirata, Jatiluhur). The effective regional freshwater consumption is modeled at **~1.70 L / kWh of IT energy**.

$$\text{Effective Water Intensity} = 1.80 + 1.70 = 3.50\text{ L/kWh IT} = \mathbf{3.50\text{ mL per Wh IT}}$$

---

## 3. Per-Component AI Energy & Water Breakdown

| Workload Component | Estimated IT Energy | Water Equivalent (`× 3.5 mL/Wh`) | Engineering Rationale |
| :--- | :--- | :--- | :--- |
| **Base Request Overhead** | `~0.14 Wh` | **`0.50 mL`** | Network routing, TLS termination, API gateway, idle GPU allocation. |
| **Fresh Input / Context (`1k tokens`)** | `~0.114 Wh` | **`0.40 mL`** | Parallel *prefill* matrix multiplication on GPU (*compute-bound*). |
| **Cached Context (`1k tokens`)** | `~0.034 Wh` | **`0.12 mL`** | Reading existing KV-cache states from HBM/DRAM without full attention recompute. |
| **Output + Thinking (`1k tokens`)** | `~0.857 Wh` | **`3.00 mL`** | Sequential *autoregressive decode* (*memory-bandwidth-bound*, ~7.5x more energy per token than prefill). Reasoning/thinking tokens are decoded token-by-token at the same cost. |
| **Local Tool Call** | `~0.057 Wh` | **`0.20 mL`** | Subprocess execution and JSON round-trip orchestration. |
| **Web Search / Fetch** | `~0.24 Wh` | **`0.85 mL`** | Search index querying, reranking, and external HTTP retrieval. |
| **Standard Image Generation** | `~3.57 Wh` | **`12.50 mL`** | ~20–50 diffusion denoising steps at ~1024×1024 resolution. |
| **HD / 4K Image Generation** | `~6.85 Wh` | **`24.00 mL`** | High-resolution synthesis, upscaling, or multi-pass image editing. |
| **Audio / Music (`1 minute`)** | `~1.28 Wh` | **`4.50 mL`** | Neural audio / spectrogram generation. |
| **Video Generation (`1 second`)** | `~20.0 Wh` | **`70.00 mL`** | 3D spatio-temporal diffusion; a 5-second clip consumes **~350 mL** (~1.6 Indonesian 220 mL mineral water cups!). |

---

## 4. Model Size & Seasonal Multipliers

### Model Tier Multiplier (`M_tier`)
- **`lite` (`0.45x`):** Small, fast models (Flash-Lite / Haiku / 8B–14B class).
- **`standard` (`0.75x`):** Everyday mid-sized models (Flash / efficient Sonnet class).
- **`frontier` (`1.25x`):** Large frontier / heavy reasoning models (Pro / Opus / Ultra class).

### West Java Seasonal Multiplier (`M_season`)
- **Wet Season (`1.00x`, October–March):** Lower ambient temperatures and abundant Citarum upstream inflow.
- **Dry Season (`1.25x`, April–September):** Higher Purwakarta-Karawang-Cikarang ambient heat raises chiller load and cooling-tower evaporation by ~25%.

---

## 5. Scientific Honesty & Real-World Caveats

When a user asks whether their prompt *literally* drained Waduk Jatiluhur just now, explain clearly:
1. **Actual Server Geography:** Most global frontier LLM inference today runs in US, Singapore, Japan, Taiwan, or European regions unless specifically hosted on an Indonesia (Jakarta/West Java) cloud region. The meter models *"what if your AI inference ran entirely on the Jatiluhur-Cikarang corridor"*.
2. **Evaporative Loss vs. Hydro Turbine Flow:** At PLTA Ir. H. Djuanda (~65 m effective head), generating `1 Wh` of electricity passes **~6.5 liters of water through the turbines** downstream into Karawang irrigation canals and Tarum Barat—but that water is **not lost**; it continues to irrigate rice paddies and supply municipal water. Our meter counts **consumptive evaporated water** (cooling towers + thermal power), not non-consumptive turbine throughput.
3. **Scale Perspective:** At $2.44 \times 10^{15}\text{ mL}$ total capacity, it would take roughly **244 trillion typical 10 mL prompts** (with zero rainfall) to empty Waduk Jatiluhur completely.
