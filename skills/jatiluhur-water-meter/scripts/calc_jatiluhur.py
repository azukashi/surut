#!/usr/bin/env python3
"""Deterministic Waduk Jatiluhur water consumption calculator for AI workloads.

Supports both Indonesian (`--lang id`) and English (`--lang en`) footers with
localized West Java benchmarks.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from dataclasses import asdict, dataclass

JATILUHUR_CAPACITY_ML = 2.44e15  # 2.44 billion m^3 expressed in milliliters
PLTA_TURBINE_FLOW_ML_PER_WH = 6500.0  # ~6.5 L/Wh non-consumptive turbine flow at ~65m head

TIER_MULTIPLIERS = {
    "lite": 0.45,
    "standard": 0.75,
    "frontier": 1.25,
}

SEASON_MULTIPLIERS = {
    "wet": 1.00,
    "dry": 1.25,
}

SEASON_ALIASES = {
    "wet": "wet",
    "dry": "dry",
    "hujan": "wet",
    "kemarau": "dry",
}


@dataclass
class WaterBreakdown:
    fresh_tokens: int
    cached_tokens: int
    output_tokens: int
    thinking_tokens: int
    tool_calls: int
    web_searches: int
    images: int
    hd_images: int
    audio_minutes: float
    video_seconds: float
    prompts_multiplier: int
    tier: str
    season: str
    lang: str
    tier_multiplier: float
    season_multiplier: float
    token_ml: float
    action_ml: float
    single_turn_ml: float
    total_ml: float
    session_ml: float
    jatiluhur_fraction_pct: float
    prompts_to_empty_jatiluhur: int
    plta_turbine_pass_liters: float
    local_comparison: str
    footer_markdown: str


def detect_season(now: dt.date | None = None) -> str:
    today = now or dt.date.today()
    return "dry" if 4 <= today.month <= 9 else "wet"


def format_local_comparison(ml: float, lang: str = "id") -> str:
    """Return a playful West Java benchmark in Indonesian (`id`) or English (`en`)."""
    if lang == "en":
        if ml < 1.0:
            drops = max(1, round(ml * 20))
            return f"~{drops} drops of Purwakarta morning dew"
        if ml < 5.0:
            return f"~{ml / 5.0:.1f} teaspoons of lukewarm roadside warkop tea"
        if ml < 30.0:
            return f"~{ml / 15.0:.1f} tablespoons of Sadang soto broth"
        if ml < 100.0:
            return f"~{ml / 50.0:.1f} street-cart shots of jamu beras kencur"
        if ml < 500.0:
            return f"~{ml / 220.0:.1f} plastic 220 mL convenience-store water cups"
        if ml < 2000.0:
            return f"~{ml / 600.0:.2f} 600 mL commuter water bottles"
        if ml < 19000.0:
            return f"~{ml / 1500.0:.2f} Indonesian boarding-house bath dippers (gayung, 1.5 L)"
        return f"~{ml / 19000.0:.2f} 19 L refillable water jugs"

    if ml < 1.0:
        drops = max(1, round(ml * 20))
        return f"~{drops} tetes embun pagi Purwakarta"
    if ml < 5.0:
        return f"~{ml / 5.0:.1f} sendok teh teh tawar warkop"
    if ml < 30.0:
        return f"~{ml / 15.0:.1f} sendok makan kuah soto Sadang"
    if ml < 100.0:
        return f"~{ml / 50.0:.1f} sloki jamu beras kencur"
    if ml < 500.0:
        return f"~{ml / 220.0:.1f} gelas air mineral kemasan 220 mL"
    if ml < 2000.0:
        return f"~{ml / 600.0:.2f} botol air mineral sedang 600 mL"
    if ml < 19000.0:
        return f"~{ml / 1500.0:.2f} gayung kamar mandi kost (1,5 L)"
    return f"~{ml / 19000.0:.2f} galon air isi ulang (19 L)"


def format_compact_k(tokens: int) -> str:
    if tokens >= 1000:
        val = tokens / 1000.0
        return f"{val:.1f}k" if val < 10 else f"{round(val)}k"
    return str(tokens)


def build_footer(
    total_ml: float,
    session_ml: float,
    comparison: str,
    ctx_str: str,
    out_str: str,
    images: int,
    hd_images: int,
    video_seconds: float,
    audio_minutes: float,
    tool_calls: int,
    web_searches: int,
    prompts_multiplier: int,
    lang: str,
) -> str:
    extras: list[str] = []
    if lang == "en":
        if images:
            extras.append(f"{images} image" + ("s" if images != 1 else ""))
        if hd_images:
            extras.append(f"{hd_images} HD image" + ("s" if hd_images != 1 else ""))
        if video_seconds > 0:
            extras.append(f"{video_seconds:g}s video")
        if audio_minutes > 0:
            extras.append(f"{audio_minutes:g}m audio")
        if tool_calls or web_searches:
            extras.append(f"{tool_calls + web_searches} tools/search")
        if prompts_multiplier > 1:
            extras.append(f"x{prompts_multiplier} prompts")
        extra_str = (" · + " + ", ".join(extras)) if extras else ""
        return (
            "---\n"
            f"💧 **Waduk Jatiluhur Water Meter:** `-{total_ml:.2f} mL` *({comparison})*\n"
            f"<sub>Breakdown: ~{ctx_str} context/input · ~{out_str} output/reasoning{extra_str} | "
            f"Session total: `-{session_ml:.2f} mL` of Jatiluhur's 2.44 quadrillion mL</sub>"
        )

    if images:
        extras.append(f"{images} gambar")
    if hd_images:
        extras.append(f"{hd_images} gambar HD")
    if video_seconds > 0:
        extras.append(f"{video_seconds:g} dtk video")
    if audio_minutes > 0:
        extras.append(f"{audio_minutes:g} mnt audio")
    if tool_calls or web_searches:
        extras.append(f"{tool_calls + web_searches} tools/search")
    if prompts_multiplier > 1:
        extras.append(f"x{prompts_multiplier} prompt")
    extra_str = (" · + " + ", ".join(extras)) if extras else ""
    return (
        "---\n"
        f"💧 **Meteran Air Waduk Jatiluhur:** `-{total_ml:.2f} mL` *(setara {comparison})*\n"
        f"<sub>Rincian: ~{ctx_str} konteks/input · ~{out_str} output/reasoning{extra_str} | "
        f"Akumulasi sesi: `-{session_ml:.2f} mL` dari 2,44 kuadriliun mL Jatiluhur</sub>"
    )


def calculate(
    fresh_tokens: int = 500,
    cached_tokens: int = 0,
    output_tokens: int = 300,
    thinking_tokens: int = 0,
    tool_calls: int = 0,
    web_searches: int = 0,
    images: int = 0,
    hd_images: int = 0,
    audio_minutes: float = 0.0,
    video_seconds: float = 0.0,
    tier: str = "frontier",
    season: str = "auto",
    prev_session_ml: float = 0.0,
    prompts_multiplier: int = 1,
    lang: str = "id",
) -> WaterBreakdown:
    resolved_season = detect_season() if season == "auto" else SEASON_ALIASES[season]
    m_tier = TIER_MULTIPLIERS[tier]
    m_season = SEASON_MULTIPLIERS[resolved_season]

    decode_tokens = output_tokens + thinking_tokens
    token_ml_raw = m_tier * (
        0.50
        + 0.40 * (fresh_tokens / 1000.0)
        + 0.12 * (cached_tokens / 1000.0)
        + 3.00 * (decode_tokens / 1000.0)
    )

    action_ml_raw = (
        0.20 * tool_calls
        + 0.85 * web_searches
        + 12.5 * images
        + 24.0 * hd_images
        + 4.50 * audio_minutes
        + 70.0 * video_seconds
    )

    token_ml_scaled = round(token_ml_raw * m_season, 2)
    action_ml_scaled = round(action_ml_raw * m_season, 2)
    single_turn_ml = round(token_ml_scaled + action_ml_scaled, 2)
    total_ml = round(single_turn_ml * max(1, prompts_multiplier), 2)
    session_ml = round(prev_session_ml + total_ml, 2)

    estimated_wh = total_ml / 3.50
    plta_liters = round((estimated_wh * PLTA_TURBINE_FLOW_ML_PER_WH) / 1000.0, 2)
    fraction_pct = (total_ml / JATILUHUR_CAPACITY_ML) * 100.0
    prompts_to_empty = int(JATILUHUR_CAPACITY_ML / max(single_turn_ml, 0.01))

    comparison = format_local_comparison(total_ml, lang=lang)
    ctx_str = format_compact_k(fresh_tokens + cached_tokens)
    out_str = format_compact_k(decode_tokens)
    footer = build_footer(
        total_ml=total_ml,
        session_ml=session_ml,
        comparison=comparison,
        ctx_str=ctx_str,
        out_str=out_str,
        images=images,
        hd_images=hd_images,
        video_seconds=video_seconds,
        audio_minutes=audio_minutes,
        tool_calls=tool_calls,
        web_searches=web_searches,
        prompts_multiplier=prompts_multiplier,
        lang=lang,
    )

    return WaterBreakdown(
        fresh_tokens=fresh_tokens,
        cached_tokens=cached_tokens,
        output_tokens=output_tokens,
        thinking_tokens=thinking_tokens,
        tool_calls=tool_calls,
        web_searches=web_searches,
        images=images,
        hd_images=hd_images,
        audio_minutes=audio_minutes,
        video_seconds=video_seconds,
        prompts_multiplier=prompts_multiplier,
        tier=tier,
        season=resolved_season,
        lang=lang,
        tier_multiplier=m_tier,
        season_multiplier=m_season,
        token_ml=token_ml_scaled,
        action_ml=action_ml_scaled,
        single_turn_ml=single_turn_ml,
        total_ml=total_ml,
        session_ml=session_ml,
        jatiluhur_fraction_pct=fraction_pct,
        prompts_to_empty_jatiluhur=prompts_to_empty,
        plta_turbine_pass_liters=plta_liters,
        local_comparison=comparison,
        footer_markdown=footer,
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Estimate Waduk Jatiluhur water consumption (mL) for an AI prompt/response turn."
    )
    parser.add_argument("--fresh-tokens", type=int, default=500, help="Fresh uncached input/context tokens")
    parser.add_argument("--cached-tokens", type=int, default=0, help="Cached context tokens read from KV-cache")
    parser.add_argument("--output-tokens", type=int, default=300, help="Generated visible output tokens")
    parser.add_argument("--thinking-tokens", type=int, default=0, help="Internal reasoning/thinking tokens")
    parser.add_argument("--tool-calls", type=int, default=0, help="Number of local tool calls")
    parser.add_argument("--web-searches", type=int, default=0, help="Number of web searches or URL fetches")
    parser.add_argument("--images", type=int, default=0, help="Number of standard generated images")
    parser.add_argument("--hd-images", type=int, default=0, help="Number of HD/4K generated images")
    parser.add_argument("--audio-minutes", type=float, default=0.0, help="Generated audio duration in minutes")
    parser.add_argument("--video-seconds", type=float, default=0.0, help="Generated video duration in seconds")
    parser.add_argument("--tier", choices=list(TIER_MULTIPLIERS), default="frontier", help="AI model size tier")
    parser.add_argument(
        "--season",
        choices=["auto", "wet", "dry", "hujan", "kemarau"],
        default="auto",
        help="West Java season (auto detects from current month)",
    )
    parser.add_argument("--prev-session-ml", type=float, default=0.0, help="Cumulative mL prior to this turn")
    parser.add_argument("--prompts", type=int, default=1, help="Prompt multiplier for batch simulations")
    parser.add_argument(
        "--lang",
        choices=["id", "en"],
        default="id",
        help="Footer & local joke language: 'id' (Indonesian) or 'en' (English)",
    )
    parser.add_argument(
        "--format",
        choices=["footer", "report", "json"],
        default="footer",
        help="Output format (default: markdown footer)",
    )

    args = parser.parse_args()
    res = calculate(
        fresh_tokens=args.fresh_tokens,
        cached_tokens=args.cached_tokens,
        output_tokens=args.output_tokens,
        thinking_tokens=args.thinking_tokens,
        tool_calls=args.tool_calls,
        web_searches=args.web_searches,
        images=args.images,
        hd_images=args.hd_images,
        audio_minutes=args.audio_minutes,
        video_seconds=args.video_seconds,
        tier=args.tier,
        season=args.season,
        prev_session_ml=args.prev_session_ml,
        prompts_multiplier=args.prompts,
        lang=args.lang,
    )

    if args.format == "json":
        print(json.dumps(asdict(res), indent=2, ensure_ascii=False))
    elif args.format == "report":
        print("=== Waduk Jatiluhur Water Meter Report ===")
        print(f"Model Tier / Season     : {res.tier} (x{res.tier_multiplier}) / {res.season} (x{res.season_multiplier})")
        print(f"Token Compute Water     : {res.token_ml:.2f} mL (single turn)")
        print(f"Media & Tools Water     : {res.action_ml:.2f} mL (single turn)")
        print(f"Total Evaporated Water  : {res.total_ml:.2f} mL ({res.local_comparison})")
        print(f"Hydro Turbine Pass-Thru : ~{res.plta_turbine_pass_liters:.2f} L (flows downstream to irrigation, not lost)")
        print(f"Jatiluhur Share         : {res.jatiluhur_fraction_pct:.16f}%")
        print(f"Prompts to Drain Dam    : ~{res.prompts_to_empty_jatiluhur:,} similar turns")
        print(f"\nFooter Preview ({res.lang}):")
        print(res.footer_markdown)
    else:
        print(res.footer_markdown)


if __name__ == "__main__":
    main()
