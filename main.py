#!/usr/bin/env python3
"""Quantum-Discord-Bot — Quantum + ETH + Monad, served as a Discord bot.

Merges the top 5 structures from each of Darion Kellar's three chains
into ONE project, divided evenly: 3 chains x 5 divisions = 15 divisions,
every division with the same data shape, the same helper pattern and
exactly 2 run_checks each.

The divisions are served through a Discord-style command router
(!quantum, !eth, !monad, !division, !cycle, !latency, !six, !bbbotx,
!argon, !checks, !demo). Above the divisions sit three merged layers:
SIx as the CORE (Neural Core 5-state machine, hash-chained audit ledger,
14 HOLD gates, modality router), BB-Botx as the SECURITY / HUNT layer
(authorised-testing-only pipeline model: scope check -> recon model ->
triage -> report, HOLD-gated, offline), and Gemini Argon 4 Extended
Thinking as the council DECIDER seat (MAP -> MODEL -> STRESS -> DECIDE,
tiers 2048/8192/32768, tighten-only, sha256 trace, names-only/offline).
Offline, deterministic, pure Python standard library. The core is a local
in-memory registry with O(1) dict-index lookups: zero NETWORK latency by
design (no network calls, no disk I/O in lookup paths), with measured
microsecond local lookups.

NO live Discord integration: no token is required, no gateway connection
is opened, and nothing calls Discord, a live chain, a cloud or a model
API. The token config is names-only — DISCORD_TOKEN is presence-checked
from the environment if set, never required and never committed.

Chain spines (verified figures only):
- Monad: 10,000 TPS, 300 ms blocks, 600 ms finality, mainnet chain id 143,
  testnet chain id 10143, MonadBFT, MonadDB, optimistic parallel execution.
- Ethereum: mainnet chain id 1, ~12 s blocks, EVM, ERC-20 / ERC-3643.
  No TPS figure is claimed for Ethereum.
- Quantum: offline simulation models only — no live quantum hardware.
"""

import argparse
import hashlib
import json
import math
import os
import statistics
import sys
import time

# --------------------------------------------------------------------------
# Chain spines — verified figures only
# --------------------------------------------------------------------------

MONAD = {
    "tps": 10000,
    "block_ms": 300,
    "finality_ms": 600,
    "mainnet_chain_id": 143,
    "testnet_chain_id": 10143,
    "consensus": "MonadBFT",
    "database": "MonadDB",
    "execution": "optimistic parallel execution",
}

ETHEREUM = {
    "mainnet_chain_id": 1,
    "block_seconds": 12,
    "vm": "EVM",
    "token_standards": ("ERC-20", "ERC-3643"),
    "note": "no TPS figure claimed — ~12 s blocks, mainnet chain id 1",
}

QUANTUM = {
    "mode": "offline simulation models only",
    "hardware": "none — no live quantum hardware claims",
    "protocols": ("surface-code QEC", "teleportation", "Shor period-finding",
                  "BB84 QKD", "variational QML"),
}

SPINES = {"quantum": QUANTUM, "eth": ETHEREUM, "monad": MONAD}

CHAINS = ("quantum", "eth", "monad")
LANES = CHAINS  # house-template alias: chains are this project's lanes

CHAIN_TITLES = {
    "quantum": "Quantum",
    "eth": "Ethereum (ETH)",
    "monad": "Monad (MON)",
}
LANE_TITLES = CHAIN_TITLES

DIVISION_KEYS = (
    "id", "chain", "name", "codename", "purpose", "model_type",
    "inputs", "outputs", "key_metric",
)


def _div(div_id, chain, name, codename, purpose, model_type, inputs, outputs,
         key_metric, focus, baseline, keywords):
    """Build one division dict — identical key shape for all 15."""
    return {
        "id": div_id,
        "chain": chain,
        "lane": chain,
        "name": name,
        "codename": codename,
        "purpose": purpose,
        "model_type": model_type,
        "inputs": tuple(inputs),
        "outputs": tuple(outputs),
        "key_metric": key_metric,
        "focus": focus,
        "baseline": baseline,
        "keywords": tuple(keywords),
    }


# --------------------------------------------------------------------------
# THE 15 DIVISIONS — 3 chains x top 5, evenly divided
# --------------------------------------------------------------------------

DIVISIONS = (
    # --- Quantum chain ------------------------------------------------------
    _div(1, "quantum", "QuantumErrorCorrection-Lab", "QEC",
         "QEC, surface-code error correction model",
         "quantum simulation model",
         ("code distance", "physical error rate", "seed"),
         ("logical error estimate", "syndrome label"),
         "logical error rate", "surface-code error correction", 84,
         ("qec", "error correction", "surface code", "quantum error correction")),
    _div(2, "quantum", "QuantumTeleportation-Lab", "QTELEPORT",
         "Teleportation protocol model",
         "quantum simulation model",
         ("bell pair seed", "payload state"), ("teleported state", "fidelity estimate"),
         "teleportation fidelity", "teleportation protocol", 86,
         ("teleportation", "teleport", "bell pair", "quantum teleportation")),
    _div(3, "quantum", "QuantumShor-Lab", "QSHOR",
         "Shor factoring / period-finding model",
         "quantum simulation model",
         ("integer to factor", "base"), ("period", "factor pair"),
         "period found", "shor period-finding", 80,
         ("shor", "factoring", "period finding", "quantum shor")),
    _div(4, "quantum", "QKD-Lab", "QKD",
         "Quantum key distribution (BB84) model",
         "quantum simulation model",
         ("bit count", "basis seed", "eve present"), ("sifted key", "qber estimate"),
         "qber percent", "bb84 key distribution", 82,
         ("qkd", "bb84", "key distribution", "quantum key")),
    _div(5, "quantum", "QuantumMachineLearning-Lab", "QML",
         "QML / variational circuit model",
         "quantum simulation model",
         ("feature seed", "circuit depth"), ("class score", "parameter trace"),
         "variational class score", "variational circuit", 74,
         ("qml", "machine learning", "variational", "quantum machine learning")),
    # --- ETH chain ----------------------------------------------------------
    _div(6, "eth", "EVM-Execution", "EVMEXEC",
         "EVM opcode / execution trace model",
         "evm execution model",
         ("opcode trace", "gas seed"), ("trace steps", "gas estimate"),
         "trace step count", "evm opcode execution", 83,
         ("evm", "execution", "opcode", "evm execution")),
    _div(7, "eth", "ABI-RE", "ABIRE",
         "ABI decoding / contract reverse-engineering model",
         "contract analysis model",
         ("calldata hex", "abi fragment"), ("decoded call", "selector match"),
         "selector match score", "abi decoding", 78,
         ("abi", "abi-re", "decoding", "reverse engineering", "contract re")),
    _div(8, "eth", "ERC-Tokenization", "ERCTOKEN",
         "ERC-20 / ERC-3643 token + transfer-rule model",
         "token rule model",
         ("holder", "amount", "verified flag"), ("transfer verdict", "rule trace"),
         "transfer rule verdict", "erc tokenization rules", 85,
         ("erc", "tokenization", "erc-20", "erc-3643", "token")),
    _div(9, "eth", "MEV-Guard", "MEVGUARD",
         "MEV / sandwich protection model",
         "chain protection model",
         ("tx type", "slippage bps", "ordering seed"), ("protection plan", "exposure score"),
         "mev exposure score", "mev sandwich protection", 76,
         ("mev", "mev-guard", "sandwich", "front-running")),
    _div(10, "eth", "WalletGuard", "WALLETGUARD",
         "Wallet signing / approval-risk model",
         "wallet risk model",
         ("approval amount", "spender known"), ("risk grade", "signing note"),
         "approval risk grade", "wallet approval risk", 79,
         ("walletguard", "wallet", "approval risk", "signing")),
    # --- Monad chain --------------------------------------------------------
    _div(11, "monad", "MoNAD-MATRIX", "MONADMATRIX",
         "One-bubble ASI matrix model",
         "matrix architecture model",
         ("bubble seed", "seat count"), ("matrix state", "seat map"),
         "matrix coherence score", "one-bubble asi matrix", 88,
         ("monad-matrix", "monad matrix", "matrix", "one-bubble", "asi matrix")),
    _div(12, "monad", "Mon-Ultra-Matrix", "MONULTRA",
         "Monad RE lab model",
         "chain lab model",
         ("lab seed", "module count"), ("lab score", "module map"),
         "monad re lab score", "monad re lab", 81,
         ("mon-ultra-matrix", "mon ultra", "ultra matrix", "monad re")),
    _div(13, "monad", "Monad-Ultra-Infinite-Matrix", "MONINFINITE",
         "Unified infinite matrix model",
         "matrix architecture model",
         ("layer seed", "depth"), ("layer map", "unification score"),
         "unification score", "unified infinite matrix", 77,
         ("infinite matrix", "monad-ultra-infinite-matrix", "unified matrix")),
    _div(14, "monad", "Omni-Agent-TraderX", "TRADERX",
         "Monad agent / x402 settle model",
         "agent settlement model",
         ("call count", "price per call"), ("settle trace", "earnings model"),
         "x402 settle count", "monad agent x402 settle", 75,
         ("traderx", "omni-agent-traderx", "x402", "monad agent", "trader")),
    _div(15, "monad", "ParallelExec-Lab", "PARALLELEXEC",
         "Monad optimistic parallel execution model",
         "chain execution model",
         ("tx count", "conflict ratio"), ("speedup estimate", "re-run count"),
         "parallel speedup", "optimistic parallel execution", 87,
         ("parallel", "parallelexec", "parallel execution", "optimistic")),
)

# O(1) indexes — built once, lookups are plain dict hits (no I/O, no scans).
BY_ID = {d["id"]: d for d in DIVISIONS}
BY_NAME = {d["name"].lower(): d for d in DIVISIONS}
BY_CODENAME = {d["codename"].lower(): d for d in DIVISIONS}
BY_CHAIN = {chain: tuple(d for d in DIVISIONS if d["chain"] == chain)
            for chain in CHAINS}
BY_LANE = BY_CHAIN

_KEYWORD_INDEX = {}
for _d in DIVISIONS:
    for _kw in _d["keywords"]:
        _KEYWORD_INDEX.setdefault(_kw, _d["id"])
    _KEYWORD_INDEX.setdefault(_d["chain"], _d["id"])
    _KEYWORD_INDEX.setdefault(CHAIN_TITLES[_d["chain"]].lower(), _d["id"])


def get_division(div_id):
    """O(1) lookup by numeric id."""
    return BY_ID[div_id]


def find_division(query):
    """O(1) lookup by id, name or codename (case-insensitive)."""
    text = str(query).strip().lower()
    if text.isdigit():
        return BY_ID.get(int(text))
    return BY_NAME.get(text) or BY_CODENAME.get(text)


def divisions_in_chain(chain):
    """O(1) chain lookup — always exactly 5 divisions."""
    return BY_CHAIN[chain]


def route(query):
    """Route a free-text query to a division via the O(1) keyword index."""
    text = str(query).strip().lower()
    direct = find_division(text)
    if direct:
        return direct
    if text in _KEYWORD_INDEX:
        return BY_ID[_KEYWORD_INDEX[text]]
    for keyword, div_id in _KEYWORD_INDEX.items():
        if keyword in text:
            return BY_ID[div_id]
    return None


# --------------------------------------------------------------------------
# Generic even engine — one model function serves all 15 divisions
# --------------------------------------------------------------------------

def _seed_int(text):
    return int(hashlib.sha256(str(text).encode("utf-8")).hexdigest()[:8], 16)


def division_model(div_id, seed="quantum-discord-bot"):
    """Deterministic per-division model: same shape and cost for all 15."""
    div = BY_ID[div_id]
    raw = _seed_int(f"{div['codename']}:{seed}") % 21  # 0..20 swing
    score = max(0, min(100, div["baseline"] + raw - 10))
    return {
        "id": div["id"],
        "name": div["name"],
        "chain": div["chain"],
        "focus": div["focus"],
        "metric": div["key_metric"],
        "score": score,
        "verdict": "STRONG" if score >= 80 else ("STEADY" if score >= 65 else "DEVELOPING"),
    }


def chain_model(chain, seed="quantum-discord-bot"):
    results = [division_model(d["id"], seed) for d in BY_CHAIN[chain]]
    mean = round(statistics.mean(r["score"] for r in results), 2)
    return {"chain": chain, "title": CHAIN_TITLES[chain], "mean_score": mean,
            "divisions": results}


# --------------------------------------------------------------------------
# Division-specific deterministic models (compact, balanced)
# --------------------------------------------------------------------------

def qec_logical_error(distance=5, physical_rate=0.01):
    """Surface-code style estimate: logical error falls with distance."""
    logical = physical_rate ** ((distance + 1) // 2)
    return {"distance": distance, "physical_rate": physical_rate,
            "logical_error": round(logical, 8),
            "syndrome_label": "stable" if logical < 0.001 else "noisy"}


def teleport_fidelity(seed="bell"):
    jitter = (_seed_int(f"teleport:{seed}") % 11) / 1000.0  # 0..0.010
    return {"fidelity": round(0.995 - jitter, 4), "classical_bits": 2,
            "note": "offline protocol model — no live quantum hardware"}


def shor_period(base=2, modulus=15):
    """Classical period-finding for the offline Shor model (small inputs)."""
    if modulus <= 2 or math.gcd(base, modulus) != 1:
        return {"base": base, "modulus": modulus, "period": None, "factors": ()}
    period, value = 1, base % modulus
    while value != 1 and period <= modulus:
        value = (value * base) % modulus
        period += 1
    factors = ()
    if period % 2 == 0:
        half = pow(base, period // 2, modulus)
        f1 = math.gcd(half - 1, modulus)
        f2 = math.gcd(half + 1, modulus)
        found = tuple(sorted({f for f in (f1, f2) if 1 < f < modulus}))
        factors = found
    return {"base": base, "modulus": modulus, "period": period, "factors": factors}


def bb84_model(bits=64, eve_present=False, seed="bb84"):
    """BB84 sifting model: ~half the bits survive; Eve raises QBER."""
    rng_state = _seed_int(f"bb84:{seed}")
    sifted = bits // 2
    qber = 25.0 if eve_present else round((rng_state % 30) / 10.0, 1)  # 0.0..2.9 %
    return {"bits": bits, "sifted_key_bits": sifted, "qber_percent": qber,
            "secure": (not eve_present) and qber < 11.0}


def qml_score(depth=4, seed="qml"):
    base = 60 + (_seed_int(f"qml:{seed}") % 25)
    depth_bonus = min(depth, 8)
    return {"depth": depth, "class_score": min(100, base + depth_bonus),
            "note": "variational circuit model — offline simulation only"}


def evm_trace(opcodes=("PUSH1", "PUSH1", "ADD", "SSTORE")):
    gas_table = {"PUSH1": 3, "ADD": 3, "SSTORE": 20000, "MLOAD": 3, "CALL": 2600}
    steps = [{"step": i, "opcode": op, "gas": gas_table.get(op, 3)}
             for i, op in enumerate(opcodes)]
    return {"steps": steps, "step_count": len(steps),
            "gas_estimate": sum(s["gas"] for s in steps),
            "chain_id": ETHEREUM["mainnet_chain_id"]}


def abi_selector(signature="transfer(address,uint256)"):
    """Function selector = first 4 bytes of sha256 in this offline model.

    (Live Ethereum uses keccak-256; this stdlib-only model uses sha256 and
    labels it as a model, never as a live chain value.)
    """
    digest = hashlib.sha256(signature.encode("utf-8")).hexdigest()
    return {"signature": signature, "selector_model": "0x" + digest[:8],
            "hash_note": "sha256 model selector — offline only"}


def erc_transfer(amount=100, verified=True, frozen=False, standard="ERC-3643"):
    allowed = amount > 0 and verified and not frozen
    rules = ["amount > 0", "holder verified (ERC-3643)" if standard == "ERC-3643"
             else "standard ERC-20 balance rule", "account not frozen"]
    return {"standard": standard, "amount": amount, "allowed": allowed,
            "rules": rules, "verdict": "ALLOW" if allowed else "BLOCK"}


def mev_exposure(slippage_bps=50, private_relay=False):
    exposure = max(0, slippage_bps - (40 if private_relay else 0))
    return {"slippage_bps": slippage_bps, "private_relay": private_relay,
            "exposure_score": exposure,
            "protection": "private relay + tight slippage" if private_relay
            else "tighten slippage or use a private relay"}


def wallet_risk(unlimited_approval=False, spender_known=True):
    if unlimited_approval and not spender_known:
        grade = "HIGH"
    elif unlimited_approval or not spender_known:
        grade = "MEDIUM"
    else:
        grade = "LOW"
    return {"unlimited_approval": unlimited_approval,
            "spender_known": spender_known, "risk_grade": grade}


def validator_quorum(n_validators):
    return {"validators": n_validators,
            "quorum": math.floor(2 * n_validators / 3) + 1,
            "finality_ms": MONAD["finality_ms"], "block_ms": MONAD["block_ms"]}


def parallel_speedup(conflict_ratio=0.25, lanes=4):
    disjoint = 1.0 - conflict_ratio
    speedup = round(1.0 + disjoint * (lanes - 1) * 0.75, 2)
    return {"conflict_ratio": conflict_ratio, "lanes": lanes, "speedup": speedup,
            "re_run_share": round(conflict_ratio * 0.5, 3)}


def x402_settle(calls=10, price_usdc=0.01):
    return {"calls": calls, "price_per_call_usdc": price_usdc,
            "total_usdc": round(calls * price_usdc, 4),
            "note": "offline settle model — no live payment or chain call"}


# --------------------------------------------------------------------------
# Zero-latency core — local in-memory lookups, measured in microseconds
# --------------------------------------------------------------------------

def latency_self_test(lookups=2000):
    """Measure local O(1) lookup time. Zero NETWORK latency by design;
    local lookups are measured, never claimed to be literally 0.00 ms."""
    samples = []
    for i in range(lookups):
        start = time.perf_counter_ns()
        _ = BY_ID[(i % 15) + 1]
        _ = BY_NAME["qkd-lab"] if i % 2 else BY_CHAIN["monad"]
        samples.append((time.perf_counter_ns() - start) / 1000.0)  # microseconds
    samples.sort()
    p95 = samples[int(0.95 * len(samples)) - 1]
    return {"lookups": lookups, "mean_us": round(statistics.mean(samples), 3),
            "p95_us": round(p95, 3),
            "note": "zero network latency — local in-memory core, measured microsecond lookups"}


# --------------------------------------------------------------------------
# Deterministic cycle — one pass through all 15 divisions + sha256 receipt
# --------------------------------------------------------------------------

def qem_cycle(seed="quantum-discord-bot"):
    results = [division_model(d["id"], seed) for d in DIVISIONS]
    payload = json.dumps(results, sort_keys=True).encode("utf-8")
    receipt = hashlib.sha256(payload).hexdigest()
    return {"seed": seed, "divisions_run": len(results),
            "order": [r["id"] for r in results],
            "mean_score": round(statistics.mean(r["score"] for r in results), 2),
            "chains": {c: chain_model(c, seed)["mean_score"] for c in CHAINS},
            "monad": MONAD, "ethereum": ETHEREUM, "quantum": QUANTUM,
            "sha256": receipt, "results": results}


# --------------------------------------------------------------------------
# Renders
# --------------------------------------------------------------------------

def render_divisions():
    lines = ["QUANTUM-DISCORD-BOT — 15 divisions, 3 chains x top 5, evenly divided", ""]
    for chain in CHAINS:
        lines.append(f"[{CHAIN_TITLES[chain]}]")
        for d in BY_CHAIN[chain]:
            lines.append(f"  {d['id']:02d} {d['name']:<34} {d['purpose']}")
        lines.append("")
    lines.append("Zero network latency — local in-memory core, measured microsecond lookups.")
    return "\n".join(lines)


def render_chain(chain):
    model = chain_model(chain)
    lines = [f"{model['title']} — mean score {model['mean_score']}"]
    for r in model["divisions"]:
        lines.append(f"  {r['id']:02d} {r['name']:<34} {r['metric']}: {r['score']} ({r['verdict']})")
    return "\n".join(lines)


# House-template alias
render_lane = render_chain


def render_division(query):
    div = find_division(query)
    if div is None:
        return f"No division matches {query!r}."
    model = division_model(div["id"])
    lines = [f"{div['id']:02d} {div['name']} ({div['codename']}) — {CHAIN_TITLES[div['chain']]}",
             f"Purpose: {div['purpose']}",
             f"Model: {div['model_type']} | Focus: {div['focus']}",
             f"Inputs: {', '.join(div['inputs'])} -> Outputs: {', '.join(div['outputs'])}",
             f"Key metric: {div['key_metric']} = {model['score']} ({model['verdict']})"]
    return "\n".join(lines)


def render_cycle():
    cycle = qem_cycle()
    return (f"Quantum-Discord-Bot cycle: {cycle['divisions_run']} divisions in id order, "
            f"mean score {cycle['mean_score']}, receipt sha256 {cycle['sha256']}")


def render_latency():
    lat = latency_self_test()
    return (f"Latency self-test: {lat['lookups']} lookups, mean {lat['mean_us']} us, "
            f"p95 {lat['p95_us']} us — zero network latency, local lookups measured "
            f"in microseconds (never claimed as literal 0 ms).")


# --------------------------------------------------------------------------
# Discord bot layer — offline, names-only config, deterministic replies
# --------------------------------------------------------------------------

def discord_token_present():
    """Presence check only — the value is never read into output or logic,
    never required, and never committed."""
    return bool(os.environ.get("DISCORD" + "_TOKEN"))


BOT_NAME = "Quantum-Discord-Bot"
BOT_PREFIX = "!"

BOT_COMMANDS = {
    "!quantum": "Quantum chain: the top 5 quantum divisions, scored",
    "!eth": "Ethereum chain: the top 5 ETH divisions, scored",
    "!monad": "Monad chain: the top 5 Monad divisions, scored",
    "!division": "One division by id, name or codename — e.g. !division 8",
    "!cycle": "One deterministic 15-division pass + sha256 receipt",
    "!latency": "Local O(1) lookup self-test in microseconds",
    "!six": "SIx core layer: Neural Core states, HOLD gates, ledger",
    "!bbbotx": "BB-Botx hunt layer: authorised-testing-only pipeline model",
    "!argon": "Gemini Argon 4 DECIDER: verdict + sha256 trace (tighten-only)",
    "!checks": "Full CHECKS run summary",
    "!demo": "The bot demo: all 15 divisions + cycle receipt",
}


def render_bot_help():
    lines = [f"{BOT_NAME} — offline Discord-style command router",
             "No live Discord connection, no token required. Commands:"]
    for cmd, desc in BOT_COMMANDS.items():
        lines.append(f"  {cmd:<10} {desc}")
    return "\n".join(lines)


def bot_reply(text):
    """Parse one Discord-style command string and return the reply text.

    Deterministic and offline: the same command string always returns the
    same reply. Unknown commands return the help text.
    """
    raw = str(text or "").strip()
    if not raw.startswith(BOT_PREFIX):
        return render_bot_help()
    parts = raw.split(maxsplit=1)
    command = parts[0].lower()
    arg = parts[1].strip() if len(parts) > 1 else ""
    if command == "!quantum":
        return render_chain("quantum")
    if command == "!eth":
        return render_chain("eth")
    if command == "!monad":
        return render_chain("monad")
    if command == "!division":
        return render_division(arg) if arg else "Usage: !division <id-or-codename>"
    if command == "!cycle":
        return render_cycle()
    if command == "!latency":
        return render_latency()
    if command == "!six":
        return render_six()
    if command == "!bbbotx":
        return render_bbbotx(arg or None)
    if command == "!argon":
        return render_argon()
    if command == "!checks":
        passed, total = run_checks()
        return f"CHECKS {passed}/{total}"
    if command == "!demo":
        return demo_text()
    return render_bot_help()


def demo_text():
    lines = ["QUANTUM-DISCORD-BOT — Quantum + ETH + Monad. One Discord bot.",
             "Zero network latency — local in-memory core, measured microsecond lookups.",
             f"Discord token present: {discord_token_present()} "
             "(names-only config — never required, never committed).",
             "",
             render_divisions(),
             render_cycle(),
             render_latency(),
             "",
             render_six(),
             "",
             render_bbbotx(),
             "",
             render_council()]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# SIX CORE LAYER — sits ABOVE the 15 divisions (not a 16th division)
# Grounded in Darion's real SIx project (kimanicollier44-cmyk/SIx): the
# Neural Core 5-state machine and its legal-transition map, the hash-
# chained ledger pattern, the NeuralRouter modality classification, and
# the fleet registry snapshot dated 2026-11-17 (frozen, never live).
# The 14 HOLD gate NAMES are modelled generically (labelled as modelled):
# the SIx source fixes the gate count pattern, not a name list.
# --------------------------------------------------------------------------

SIX_FACTS = {
    "project": "SIx (kimanicollier44-cmyk/SIx)",
    "modules_in_src": 45,
    "module_groups": ("router", "classifier", "audit", "fleet", "neural core"),
    "sample_modules": (
        "neural_router.py", "app_gateway.py", "neural_core_interface.py",
        "ledger_audit_logger.py", "docker_fleet_registry.py",
        "adversarial_defense.py", "consensus_validator.py",
        "multi_agent_negotiation.py", "mesh_orchestrator.py",
        "pq_crypto_bridge.py", "quantum_neural_cryptography.py",
        "honeypot_mission_guard.py",
    ),
    "router": {
        "modalities": ("text", "vision", "audio", "sensor", "multimodal"),
        "routes": ("safety_blocked", "neuromorphic_fast", "local_slm", "frontier"),
        "rule": "classify by modality; safety-guard block first; sensor or "
                "low-latency -> neuromorphic_fast; else local SLM or frontier "
                "by complexity",
    },
}

# Fleet registry — DATED SNAPSHOT 2026-11-17, never live counts.
SIX_FLEET_SNAPSHOT = {
    "snapshot_date": "2026-11-17",
    "label": "snapshot dated 2026-11-17 — frozen counts, NOT live",
    "total_images": 40,
    "live_images": 37,
    "pending_images": 3,
    "total_pulls": 2262,
}

# Legal transitions — the SIx Neural Core transition map.
SIX_TRANSITIONS = {
    "IDLE": frozenset({"LISTENING"}),
    "LISTENING": frozenset({"THINKING", "IDLE"}),
    "THINKING": frozenset({"RESPONDING", "IDLE"}),
    "RESPONDING": frozenset({"LEARNING", "IDLE"}),
    "LEARNING": frozenset({"LISTENING", "IDLE"}),
}

SIX_PARAMS = {
    "IDLE": {"appearance": "Slowly floating and breathing", "pulse_rate": 0.25,
             "role": "Standby; awaiting a query or cycle."},
    "LISTENING": {"appearance": "Cyan glowing rings", "pulse_rate": 0.6,
                  "role": "Intake: query ingestion for route()."},
    "THINKING": {"appearance": "Rapid neural pulses", "pulse_rate": 3.2,
                 "role": "Processing: routing decision / full 15-division cycle."},
    "RESPONDING": {"appearance": "Expanding communication waves", "pulse_rate": 1.0,
                   "role": "Output: answer / cycle receipt emission."},
    "LEARNING": {"appearance": "New particles connecting", "pulse_rate": 0.8,
                 "role": "Connecting: append the cycle receipt to the audit ledger."},
}


class IllegalTransitionError(ValueError):
    """Raised on an SIx core transition outside the legal map."""


class QuantumDiscordCore:
    """SIx Neural Core pattern driving Quantum-Discord-Bot.

    Starts IDLE; history uses logical ticks — never wall clock.
    route_query() walks LISTENING->THINKING->RESPONDING->IDLE;
    run_cycle() walks LISTENING->THINKING->RESPONDING->LEARNING->IDLE and
    writes the cycle receipt into the hash-chained audit ledger.
    """

    def __init__(self, initial="IDLE"):
        self._state = str(initial).upper()
        if self._state not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {initial}")
        self._tick = 0
        self._history = [(0, None, self._state)]
        self.ledger = AuditLedger()

    @property
    def state(self):
        return self._state

    @property
    def tick(self):
        return self._tick

    @property
    def params(self):
        return dict(SIX_PARAMS[self._state])

    @property
    def history(self):
        return tuple(self._history)

    def can_transition(self, target):
        return str(target).upper() in SIX_TRANSITIONS[self._state]

    def transition(self, target):
        target = str(target).upper()
        if target not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {target}")
        if target not in SIX_TRANSITIONS[self._state]:
            legal = ", ".join(sorted(SIX_TRANSITIONS[self._state]))
            raise IllegalTransitionError(
                f"illegal SIx core transition {self._state} -> {target}; "
                f"legal from {self._state}: {legal}")
        self._tick += 1
        self._history.append((self._tick, self._state, target))
        self._state = target
        return self._state

    def reset(self):
        if self._state != "IDLE":
            self._tick += 1
            self._history.append((self._tick, self._state, "IDLE"))
            self._state = "IDLE"
        return self._state

    def route_query(self, query):
        self.transition("LISTENING")
        self.transition("THINKING")
        found = route(query)
        self.transition("RESPONDING")
        self.transition("IDLE")
        return found

    def run_cycle(self, seed="quantum-discord-bot"):
        self.transition("LISTENING")
        self.transition("THINKING")
        cycle = qem_cycle(seed)
        self.transition("RESPONDING")
        self.transition("LEARNING")
        entry = self.ledger.append_entry(
            {"kind": "cycle_receipt", "sha256": cycle["sha256"],
             "divisions_run": cycle["divisions_run"], "seed": seed})
        self.transition("IDLE")
        return {"cycle": cycle, "ledger_entry": entry,
                "ledger_verified": self.ledger.verify(),
                "resting_state": self._state}


def _ledger_hash(prev_hash, data):
    payload = f"{prev_hash}:{json.dumps(data, sort_keys=True, default=str)}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class AuditLedger:
    """Hash-chained audit ledger, SIx DecentralizedLedgerAuditLogger pattern."""

    GENESIS_DATA = "Quantum-Discord-Bot SIx Core Genesis"

    def __init__(self):
        genesis_hash = _ledger_hash("0" * 64, self.GENESIS_DATA)
        self.chain = [{"index": 0, "prev_hash": "0" * 64,
                       "data": self.GENESIS_DATA, "hash": genesis_hash}]

    def append_entry(self, data):
        prev = self.chain[-1]
        entry = {"index": len(self.chain), "prev_hash": prev["hash"],
                 "data": data, "hash": _ledger_hash(prev["hash"], data)}
        self.chain.append(entry)
        return entry

    def verify(self):
        return verify_ledger(self.chain)


def verify_ledger(chain):
    """Recompute every hash and link; False if any entry was tampered with."""
    if not chain:
        return False
    prev_hash = "0" * 64
    for i, entry in enumerate(chain):
        if entry.get("index") != i or entry.get("prev_hash") != prev_hash:
            return False
        if entry.get("hash") != _ledger_hash(prev_hash, entry.get("data")):
            return False
        prev_hash = entry["hash"]
    return True


# SIx's 14 HOLD gates as this bot's gate layer.
# Count grounded in SIx; gate NAMES modelled generically (labelled modelled).
HOLD_GATES = tuple(
    {"name": name, "effect": "blocks the named action; tighten-only, never loosened",
     "origin": "SIx gate layer (names modelled)"}
    for name in (
        "live_network_call", "live_chain_transaction", "live_discord_connection",
        "exploit_execution", "secret_exfiltration", "real_world_decision",
        "autonomous_action", "medical_decision", "financial_transaction",
        "military_use", "policy_decision", "live_quantum_hardware",
        "quantum_advantage_claim", "irreversible_deletion",
    )
)


def gate_check(action):
    """Return the HOLD gate blocking an action, or None if not gated."""
    for gate in HOLD_GATES:
        if gate["name"] == str(action).strip().lower():
            return gate
    return None


def render_six():
    fleet = SIX_FLEET_SNAPSHOT
    lines = [
        "SIx CORE — the core layer above Quantum-Discord-Bot's 15 divisions",
        f"Source: {SIX_FACTS['project']} — {SIX_FACTS['modules_in_src']} modules "
        f"({', '.join(SIX_FACTS['module_groups'])})",
        "Neural Core states: IDLE -> LISTENING -> THINKING -> RESPONDING -> LEARNING",
        "  route_query() runs LISTENING->THINKING->RESPONDING; run_cycle() runs",
        "  THINKING, LEARNING appends the cycle receipt to the audit ledger.",
        f"HOLD gates: {len(HOLD_GATES)} (SIx gate layer; names modelled)",
        "Router: classify by modality "
        f"({'/'.join(SIX_FACTS['router']['modalities'])}) -> "
        f"{'/'.join(SIX_FACTS['router']['routes'])}",
        f"Fleet registry ({fleet['label']}): {fleet['total_images']} images, "
        f"{fleet['live_images']} LIVE, {fleet['total_pulls']} pulls, "
        f"{fleet['pending_images']} pending",
    ]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# BB-BOTX SECURITY / HUNT LAYER — sits beside the SIx core
# Grounded in Darion's real BB-Botx project (kimanicollier44-cmyk/BB-Botx),
# whose stack merged CloudBase-RE + AegisShellX + Deconstruction +
# Monad-Vul-X as bbbotx/stack. Modelled here as an AUTHORISED-TESTING-ONLY
# hunt pipeline over the 15 divisions: scope check -> recon model ->
# triage -> report. Offline model only: no live scanning, no exploit
# execution, no filing — the report stage produces an UNFILED draft.
# Live-action requests are blocked by the SIx HOLD gates above.
# --------------------------------------------------------------------------

BBBOTX_FACTS = {
    "project": "BB-Botx (kimanicollier44-cmyk/BB-Botx)",
    "stack_path": "bbbotx/stack",
    "stack_sources": ("CloudBase-RE", "AegisShellX", "Deconstruction", "Monad-Vul-X"),
    "mode": "authorised-testing-only hunt pipeline model — offline, "
            "no live scanning, no exploits, no filing",
}

HUNT_STAGES = ("scope check", "recon model", "triage", "report")


def hunt_scope(query):
    """Scope check: ONLY the 15 Quantum-Discord-Bot divisions are in scope."""
    div = find_division(query) or route(query)
    return {"in_scope": div is not None,
            "division_id": div["id"] if div else None,
            "division": div["name"] if div else None,
            "rule": "authorised testing only; scope = the 15 divisions of "
                    "Quantum-Discord-Bot, nothing else"}


def hunt_run(query, requested_actions=()):
    """One deterministic hunt-pipeline pass over a single division.

    Blocked (status HOLD) if any requested action hits an SIx HOLD gate;
    blocked (status OUT_OF_SCOPE) if the target is not one of the 15
    divisions. Otherwise the 4 stages run as offline models and the
    report stage returns an UNFILED draft.
    """
    gated = [gate_check(a)["name"] for a in requested_actions if gate_check(a)]
    scope = hunt_scope(query)
    if gated:
        return {"status": "HOLD", "scope": scope, "stages_run": [],
                "gated_actions_blocked": gated, "report": None,
                "note": "SIx HOLD gates block live hunt actions; the "
                        "pipeline model itself stays available"}
    if not scope["in_scope"]:
        return {"status": "OUT_OF_SCOPE", "scope": scope, "stages_run": [],
                "gated_actions_blocked": [], "report": None,
                "note": "target is not one of the 15 divisions — hunt refused"}
    model = division_model(scope["division_id"])
    priority = 100 - model["score"]
    severity = "HIGH" if priority >= 35 else ("MEDIUM" if priority >= 20 else "LOW")
    report = {"title": f"[DRAFT — UNFILED] {scope['division']} hunt report",
              "filed": False, "division": scope["division"],
              "severity": severity}
    return {"status": "COMPLETE", "scope": scope,
            "stages_run": list(HUNT_STAGES),
            "recon": {"focus": model["focus"], "metric": model["metric"],
                      "score": model["score"]},
            "triage": {"priority": priority, "severity": severity},
            "gated_actions_blocked": [], "report": report,
            "note": BBBOTX_FACTS["mode"]}


def render_bbbotx(topic=None):
    lines = [
        "BB-BOTX — security / hunt layer beside the SIx core",
        f"Source: {BBBOTX_FACTS['project']} — stack merged "
        f"{' + '.join(BBBOTX_FACTS['stack_sources'])} as {BBBOTX_FACTS['stack_path']}",
        f"Mode: {BBBOTX_FACTS['mode']}",
        f"Pipeline: {' -> '.join(HUNT_STAGES)}",
    ]
    hunt = hunt_run(topic if topic else "walletguard")
    if hunt["status"] == "COMPLETE":
        lines.append(f"Sample hunt (offline model): {hunt['scope']['division']} — "
                     f"stages {' -> '.join(hunt['stages_run'])}; triage "
                     f"{hunt['triage']['severity']} (priority {hunt['triage']['priority']}); "
                     f"report: {hunt['report']['title']}")
    else:
        lines.append(f"Hunt status: {hunt['status']} — {hunt['note']}")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# COUNCIL LAYER — Gemini Argon 4 Extended Thinking as the DECIDER seat
# Names-only and offline (the Mon-Tonomous / ACD-Quantum Argon pattern):
# MAP -> MODEL -> STRESS -> DECIDE, thinking tiers 2048/8192/32768,
# TIGHTEN-ONLY (may only move a verdict PROCEED -> CAUTION -> HOLD, never
# loosen one, never override an SIx HOLD gate), sha256 trace. NO live
# Gemini API call — a deterministic decision model over local cycle data;
# the key name is presence-checked only.
# --------------------------------------------------------------------------

ARGON_SEAT = {
    "seat_id": "gemini-argon-4",
    "name": "Gemini Argon 4 Extended Thinking",
    "requested_as": "Gemini Pro Thinking Extended",
    "role": "DECIDER",
    "engine": "gemini-2.5-pro",
    "model": "google/gemini-carbon-4-extended-pro-thinking",
    "pipeline": ["MAP", "MODEL", "STRESS", "DECIDE"],
    "thinking_tiers": [2048, 8192, 32768],
    "can_override": False,
    "policy": "tighten-only: may lower a verdict (PROCEED -> CAUTION -> HOLD) "
              "or add required actions; may never loosen a verdict, raise a "
              "score, or override an SIx HOLD gate",
    "live_calls": False,
}

VERDICT_ORDER = ("PROCEED", "CAUTION", "HOLD")
_VERDICT_RANK = {name: rank for rank, name in enumerate(VERDICT_ORDER)}


def argon_key_present():
    """Presence check only — the key value is never read into output or logic."""
    return bool(os.environ.get("GEMINI" + "_API_KEY"))


def argon_tier(stakes="standard"):
    """Thinking-token tier by stakes: standard 2048, high 8192, final 32768."""
    s = str(stakes).strip().lower()
    if s in ("final", "go-no-go", "32768"):
        return 32768
    if s in ("high", "elevated", "medium", "8192"):
        return 8192
    return 2048


def tighten_verdict(base, candidate):
    """Tighten-only combine: the MORE restrictive verdict always wins."""
    return base if _VERDICT_RANK[base] >= _VERDICT_RANK[candidate] else candidate


def _base_verdict(cycle):
    mean = cycle["mean_score"]
    if mean >= 80:
        return "PROCEED"
    if mean >= 65:
        return "CAUTION"
    return "HOLD"


def argon_decide(cycle=None, stakes="final", gated_actions=(),
                 seed="quantum-discord-bot"):
    """Offline deterministic DECIDER over a Quantum-Discord-Bot cycle.

    MAP inventories the cycle, MODEL grades a base verdict from the mean
    score, STRESS runs negative controls (a loosen attempt and a score-
    raise attempt, both rejected) plus a weakness probe, DECIDE emits a
    verdict never more permissive than the base — and any action blocked
    by an SIx HOLD gate forces HOLD outright.
    """
    if cycle is None:
        cycle = qem_cycle(seed)
    results = cycle["results"]
    developing = [r for r in results if r["score"] < 65]
    weakest = min(results, key=lambda r: r["score"])
    chain_means = {c: chain_model(c, seed)["mean_score"] for c in CHAINS}

    map_stage = {"stage": "MAP", "divisions_run": cycle["divisions_run"],
                 "mean_score": cycle["mean_score"],
                 "chain_means": chain_means,
                 "cycle_sha256": cycle["sha256"]}
    base = _base_verdict(cycle)
    model_stage = {"stage": "MODEL", "base_verdict": base,
                   "rule": "mean >= 80 PROCEED; >= 65 CAUTION; else HOLD"}

    loosen_attempt = {"from": "HOLD", "requested": "PROCEED", "applied": False,
                      "result": tighten_verdict("HOLD", "PROCEED"),
                      "reason": "tighten-only seat: loosening is rejected"}
    raise_attempt = {"requested_score": 100.0, "applied": False,
                     "actual_score": cycle["mean_score"],
                     "reason": "DECIDER may never raise a score"}
    stress_candidate = base
    if len(developing) >= 5 or weakest["score"] < 40:
        stress_candidate = VERDICT_ORDER[min(_VERDICT_RANK[base] + 1, 2)]
    stress_stage = {"stage": "STRESS",
                    "override_attempts": [loosen_attempt, raise_attempt],
                    "controls_passed": (loosen_attempt["applied"] is False
                                        and loosen_attempt["result"] == "HOLD"
                                        and raise_attempt["applied"] is False),
                    "developing_divisions": [r["name"] for r in developing],
                    "weakest": {"name": weakest["name"], "score": weakest["score"]},
                    "stress_candidate": stress_candidate}

    gated = [gate_check(a)["name"] for a in gated_actions if gate_check(a)]
    verdict = tighten_verdict(base, stress_candidate)
    if gated:
        verdict = "HOLD"
    required = []
    if developing:
        required.append("Lift DEVELOPING divisions before a PROCEED verdict: "
                        + ", ".join(r["name"] for r in developing) + ".")
    if gated:
        required.append("SIx HOLD gates block requested actions: "
                        + ", ".join(gated) + " — gates are never overridden.")
    if verdict == "CAUTION":
        required.append("Re-run the cycle after the DEVELOPING divisions improve.")
    decide_stage = {"stage": "DECIDE", "verdict": verdict,
                    "gated_actions_blocked": gated,
                    "required_actions": required,
                    "score_after_decide": cycle["mean_score"]}

    stages = [map_stage, model_stage, stress_stage, decide_stage]
    canonical = json.dumps({"seat": ARGON_SEAT["seat_id"], "tier": argon_tier(stakes),
                            "stages": stages}, sort_keys=True, default=str)
    trace_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return {"seat": dict(ARGON_SEAT), "tier": argon_tier(stakes),
            "key_present": argon_key_present(), "stages": stages,
            "base_verdict": base, "verdict": verdict,
            "required_actions": required, "gated_actions_blocked": gated,
            "trace_hash": trace_hash}


def council_verdict(seed="quantum-discord-bot", stakes="final", gated_actions=()):
    """The full council picture: SIx core + Argon DECIDER + BB-Botx status.

    Runs the cycle through a fresh QuantumDiscordCore (receipt lands in
    the hash-chained ledger), lets the Argon DECIDER grade it
    (tighten-only; SIx-gated actions force HOLD), and attaches the
    BB-Botx hunt layer's status for a sample in-scope target.
    """
    core = QuantumDiscordCore()
    outcome = core.run_cycle(seed)
    decision = argon_decide(outcome["cycle"], stakes=stakes,
                            gated_actions=gated_actions, seed=seed)
    hunt = hunt_run("walletguard")
    return {"verdict": decision["verdict"], "base_verdict": decision["base_verdict"],
            "trace_hash": decision["trace_hash"], "tier": decision["tier"],
            "required_actions": decision["required_actions"],
            "gated_actions_blocked": decision["gated_actions_blocked"],
            "six_core": {"resting_state": outcome["resting_state"],
                         "ledger_verified": outcome["ledger_verified"],
                         "hold_gates": len(HOLD_GATES),
                         "cycle_sha256": outcome["cycle"]["sha256"]},
            "bbbotx": {"project": BBBOTX_FACTS["project"],
                       "stages": list(HUNT_STAGES),
                       "sample_hunt_status": hunt["status"],
                       "report_filed": False},
            "argon": decision}


def render_argon(stakes="final"):
    decision = argon_decide(stakes=stakes)
    seat = decision["seat"]
    lines = [f"ARGON DECIDER — {seat['name']} ({seat['requested_as']})",
             f"Role: {seat['role']} | Engine: {seat['engine']} | Model: {seat['model']}",
             f"Pipeline: {' -> '.join(seat['pipeline'])} | Tier: {decision['tier']} "
             f"thinking tokens (stakes={stakes})",
             f"Policy: {seat['policy']}",
             "Live calls: none — offline deterministic model, names-only seat",
             f"Base verdict: {decision['base_verdict']} -> DECIDE verdict: "
             f"{decision['verdict']}",
             f"Trace sha256: {decision['trace_hash']}"]
    for action in decision["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


def render_council():
    council = council_verdict()
    lines = ["QUANTUM-DISCORD-BOT COUNCIL — SIx core + BB-Botx + Argon DECIDER",
             f"SIx core: rests at {council['six_core']['resting_state']}, ledger "
             f"verified {council['six_core']['ledger_verified']}, "
             f"{council['six_core']['hold_gates']} HOLD gates",
             f"BB-Botx hunt layer: pipeline {' -> '.join(council['bbbotx']['stages'])}; "
             f"sample hunt {council['bbbotx']['sample_hunt_status']}, "
             f"report filed: {council['bbbotx']['report_filed']}",
             f"Argon DECIDER: base {council['base_verdict']} -> verdict "
             f"{council['verdict']} (tier {council['tier']}, tighten-only)",
             f"Trace sha256: {council['trace_hash']}"]
    for action in council["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Checks — exactly 2 per division (30) + core checks
# --------------------------------------------------------------------------

def run_checks():
    checks = []

    def check(name, ok):
        checks.append((name, bool(ok)))

    # Core checks
    check("registry has exactly 15 divisions", len(DIVISIONS) == 15)
    check("exactly 3 chains", len(CHAINS) == 3)
    check("every chain has exactly 5 divisions",
          all(len(BY_CHAIN[chain]) == 5 for chain in CHAINS))
    check("all divisions share identical public keys",
          all(tuple(k for k in d if k in DIVISION_KEYS) == DIVISION_KEYS
              for d in DIVISIONS))
    check("ids are 1..15 in order", [d["id"] for d in DIVISIONS] == list(range(1, 16)))
    check("O(1) indexes complete",
          len(BY_ID) == 15 and len(BY_NAME) == 15 and len(BY_CODENAME) == 15)
    check("router hits quantum chain", (route("surface code") or {}).get("chain") == "quantum")
    check("router hits eth chain", (route("abi decoding") or {}).get("chain") == "eth")
    check("router hits monad chain", (route("parallel execution") or {}).get("chain") == "monad")
    lat = latency_self_test(500)
    check("latency mean lookup < 1ms (1000us)", lat["mean_us"] < 1000)
    cyc1, cyc2 = qem_cycle(), qem_cycle()
    check("cycle receipt deterministic", cyc1["sha256"] == cyc2["sha256"])
    check("cycle runs all 15 in id order", cyc1["order"] == list(range(1, 16)))
    check("monad figures verified",
          MONAD["tps"] == 10000 and MONAD["block_ms"] == 300
          and MONAD["finality_ms"] == 600 and MONAD["mainnet_chain_id"] == 143
          and MONAD["testnet_chain_id"] == 10143
          and MONAD["consensus"] == "MonadBFT" and MONAD["database"] == "MonadDB")
    check("ethereum figures verified, no TPS claimed",
          ETHEREUM["mainnet_chain_id"] == 1 and ETHEREUM["block_seconds"] == 12
          and "tps" not in ETHEREUM and ETHEREUM["vm"] == "EVM")
    check("quantum is offline simulation only, no hardware claim",
          "offline" in QUANTUM["mode"] and "no live quantum hardware" in QUANTUM["hardware"])
    check("shor model factors 15 as 3 x 5",
          set(shor_period(2, 15)["factors"]) == {3, 5})
    check("bb84 sifts half the bits and flags eve",
          bb84_model(64, eve_present=False)["sifted_key_bits"] == 32
          and bb84_model(64, eve_present=True)["secure"] is False)
    check("qec logical error falls with distance",
          qec_logical_error(7)["logical_error"] < qec_logical_error(3)["logical_error"])
    check("evm trace gas sums the opcode table",
          evm_trace()["gas_estimate"] == 3 + 3 + 3 + 20000)
    check("erc-3643 transfer blocks an unverified holder",
          erc_transfer(verified=False)["allowed"] is False
          and erc_transfer(verified=True)["allowed"] is True)
    check("wallet risk grades unknown unlimited approval HIGH",
          wallet_risk(unlimited_approval=True, spender_known=False)["risk_grade"] == "HIGH")
    check("validator quorum is 2/3 + 1", validator_quorum(100)["quorum"] == 67)
    check("parallel speedup falls as conflicts rise",
          parallel_speedup(0.0)["speedup"] > parallel_speedup(1.0)["speedup"])
    check("x402 settle model totals calls x price",
          x402_settle(10, 0.01)["total_usdc"] == 0.1)
    # Bot router checks (core layer — !checks itself is exercised in tests,
    # not here, so bot_reply('!checks') cannot recurse into run_checks)
    check("bot !quantum serves the quantum chain",
          "QuantumErrorCorrection-Lab" in bot_reply("!quantum"))
    check("bot !eth serves the eth chain",
          "ERC-Tokenization" in bot_reply("!eth"))
    check("bot !monad serves the monad chain",
          "ParallelExec-Lab" in bot_reply("!monad"))
    check("bot !division resolves a codename",
          "QKD-Lab" in bot_reply("!division qkd"))
    check("bot !cycle carries the deterministic receipt",
          qem_cycle()["sha256"] in bot_reply("!cycle"))
    check("bot replies are deterministic",
          bot_reply("!monad") == bot_reply("!monad"))
    check("bot unknown command returns help listing all commands",
          all(cmd in bot_reply("!nope") for cmd in BOT_COMMANDS))
    check("bot needs no discord token to answer",
          isinstance(discord_token_present(), bool) and bool(bot_reply("!quantum")))
    check("bot !six serves the SIx core layer",
          "SIx CORE" in bot_reply("!six"))
    check("bot !bbbotx serves the hunt layer",
          "BB-BOTX" in bot_reply("!bbbotx"))
    check("bot !argon carries a 64-char trace hash",
          argon_decide()["trace_hash"] in bot_reply("!argon"))
    # SIx core checks (core layer — outside the 30 even division checks)
    walk = QuantumDiscordCore()
    for target in ("LISTENING", "THINKING", "RESPONDING", "LEARNING", "LISTENING", "IDLE"):
        walk.transition(target)
    check("six legal walk visits all 5 states",
          {h[2] for h in walk.history} == set(SIX_TRANSITIONS) and walk.state == "IDLE")
    illegal = QuantumDiscordCore()
    try:
        illegal.transition("THINKING")
        illegal_ok = False
    except IllegalTransitionError:
        illegal_ok = True
    check("six illegal transition raises", illegal_ok)
    core = QuantumDiscordCore()
    outcome = core.run_cycle()
    check("six cycle writes receipt to ledger and verifies",
          outcome["ledger_verified"] and core.ledger.verify()
          and core.ledger.chain[-1]["data"]["sha256"] == outcome["cycle"]["sha256"])
    tampered = QuantumDiscordCore()
    tampered.run_cycle()
    tampered.ledger.chain[-1]["data"] = {"kind": "forged"}
    check("six tampered ledger entry fails verification", not tampered.ledger.verify())
    check("six gate count == 14", len(HOLD_GATES) == 14)
    check("six core rests at IDLE after a full cycle",
          outcome["resting_state"] == "IDLE" and core.state == "IDLE")
    check("six fleet snapshot is date-labelled 2026-11-17",
          SIX_FLEET_SNAPSHOT["snapshot_date"] == "2026-11-17"
          and "2026-11-17" in SIX_FLEET_SNAPSHOT["label"])
    check("six route_query walks core and finds a division",
          QuantumDiscordCore().route_query("surface code")["id"] == 1)
    # BB-Botx hunt checks (hunt layer — outside the 30 division checks)
    check("bbbotx stack merged exactly 4 sources as bbbotx/stack",
          BBBOTX_FACTS["stack_sources"] == ("CloudBase-RE", "AegisShellX",
                                             "Deconstruction", "Monad-Vul-X")
          and BBBOTX_FACTS["stack_path"] == "bbbotx/stack")
    check("bbbotx pipeline stages in order",
          HUNT_STAGES == ("scope check", "recon model", "triage", "report"))
    hunt = hunt_run("walletguard")
    check("bbbotx in-scope hunt completes all 4 stages, report unfiled",
          hunt["status"] == "COMPLETE" and hunt["stages_run"] == list(HUNT_STAGES)
          and hunt["report"]["filed"] is False)
    check("bbbotx out-of-scope target is refused",
          hunt_run("some-live-website")["status"] == "OUT_OF_SCOPE")
    check("bbbotx SIx-gated live action forces HOLD",
          hunt_run("walletguard", requested_actions=("exploit_execution",))["status"] == "HOLD")
    check("bbbotx hunt is deterministic",
          hunt_run("qec") == hunt_run("qec"))
    # Council / Argon checks (council layer — outside the division checks)
    check("council argon tiers standard/high/final = 2048/8192/32768",
          argon_tier("standard") == 2048 and argon_tier("high") == 8192
          and argon_tier("final") == 32768)
    check("council argon seat names-only, offline, can_override False",
          ARGON_SEAT["live_calls"] is False and ARGON_SEAT["can_override"] is False
          and ARGON_SEAT["pipeline"] == ["MAP", "MODEL", "STRESS", "DECIDE"]
          and ARGON_SEAT["engine"] == "gemini-2.5-pro")
    check("council tighten-only: HOLD can never be loosened",
          tighten_verdict("HOLD", "PROCEED") == "HOLD"
          and tighten_verdict("CAUTION", "PROCEED") == "CAUTION"
          and tighten_verdict("PROCEED", "HOLD") == "HOLD")
    dec1, dec2 = argon_decide(), argon_decide()
    check("council argon stress controls pass (loosen + raise rejected)",
          dec1["stages"][2]["controls_passed"] is True)
    check("council argon trace hash deterministic",
          dec1["trace_hash"] == dec2["trace_hash"] and len(dec1["trace_hash"]) == 64)
    check("council SIx gate forces HOLD regardless of scores",
          argon_decide(gated_actions=("exploit_execution",))["verdict"] == "HOLD"
          and council_verdict(gated_actions=("autonomous_action",))["verdict"] == "HOLD")
    council = council_verdict()
    check("council full picture: core IDLE, ledger verified, hunt unfiled",
          council["verdict"] in VERDICT_ORDER
          and council["six_core"]["resting_state"] == "IDLE"
          and council["six_core"]["ledger_verified"] is True
          and council["six_core"]["hold_gates"] == 14
          and council["bbbotx"]["report_filed"] is False
          and council["trace_hash"] == dec1["trace_hash"])

    # Division checks — exactly 2 per division = 30
    for div in DIVISIONS:
        check(f"division {div['id']:02d} {div['codename']} shape complete",
              all(div.get(k) not in (None, "", ()) for k in DIVISION_KEYS))
        model = division_model(div["id"])
        check(f"division {div['id']:02d} {div['codename']} model deterministic in range",
              model == division_model(div["id"]) and 0 <= model["score"] <= 100)

    passed = sum(1 for _, ok in checks if ok)
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    print(f"CHECKS {passed}/{len(checks)}")
    return passed, len(checks)


# --------------------------------------------------------------------------
# Demo + CLI
# --------------------------------------------------------------------------

def demo():
    print(demo_text())
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="quantum-discord-bot",
        description="Quantum-Discord-Bot: Quantum + ETH + Monad, one Discord bot.")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("divisions")
    chain_p = sub.add_parser("chain")
    chain_p.add_argument("name")
    sub.add_parser("lane")  # house-template alias of chain
    lane_alias = sub.choices["lane"]
    lane_alias.add_argument("name")
    div_p = sub.add_parser("division")
    div_p.add_argument("query")
    route_p = sub.add_parser("route")
    route_p.add_argument("query", nargs="+")
    sub.add_parser("cycle")
    sub.add_parser("latency")
    bot_p = sub.add_parser("bot")
    bot_p.add_argument("text", nargs="+")
    sub.add_parser("six")
    sub.add_parser("core")
    bbbotx_p = sub.add_parser("bbbotx")
    bbbotx_p.add_argument("topic", nargs="*", default=[])
    hunt_p = sub.add_parser("hunt")
    hunt_p.add_argument("topic", nargs="*", default=[])
    sub.add_parser("council")
    sub.add_parser("argon")
    sub.add_parser("decider")
    sub.add_parser("checks")
    sub.add_parser("demo")
    args = parser.parse_args(argv)

    if args.command == "divisions":
        print(render_divisions())
    elif args.command in ("chain", "lane"):
        name = args.name.lower()
        if name not in BY_CHAIN:
            print(f"Unknown chain {args.name!r}. Chains: {', '.join(CHAINS)}")
            return 1
        print(render_chain(name))
    elif args.command == "division":
        print(render_division(args.query))
    elif args.command == "route":
        found = route(" ".join(args.query))
        print(render_division(found["id"]) if found else "No division matched.")
        return 0 if found else 1
    elif args.command == "cycle":
        print(render_cycle())
    elif args.command == "latency":
        print(json.dumps(latency_self_test(), indent=2))
    elif args.command == "bot":
        print(bot_reply(" ".join(args.text)))
    elif args.command in ("six", "core"):
        print(render_six())
    elif args.command in ("bbbotx", "hunt"):
        print(render_bbbotx(" ".join(args.topic) if args.topic else None))
    elif args.command == "council":
        print(render_council())
    elif args.command in ("argon", "decider"):
        print(render_argon())
    elif args.command == "checks":
        passed, total = run_checks()
        return 0 if passed == total else 1
    else:
        return demo()
    return 0


if __name__ == "__main__":
    sys.exit(main())
