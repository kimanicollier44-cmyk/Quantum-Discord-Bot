# QUANTUM-DISCORD-BOT

![cover](assets/cover.png)

**Quantum + ETH + Monad. 15 Divisions. One Discord Bot.**
*Top 5 of each chain, merged into one offline command router.*

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![stdlib](https://img.shields.io/badge/stdlib-only-2ea44f)
![dependencies](https://img.shields.io/badge/dependencies-0-cb3837)
![tests](https://img.shields.io/badge/tests-42_passing-2ea44f)
![CHECKS](https://img.shields.io/badge/CHECKS-86%2F86-2ea44f)
![divisions](https://img.shields.io/badge/divisions-15-7c3aed)
![Discord](https://img.shields.io/badge/Discord-bot-5865F2?logo=discord&logoColor=white)
![Ethereum](https://img.shields.io/badge/Ethereum-EVM-3C3C3D?logo=ethereum&logoColor=white)
![Monad](https://img.shields.io/badge/Monad-10k_TPS-836EF9)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)
![offline](https://img.shields.io/badge/offline-deterministic-0e7c61)
![CI](https://github.com/kimanicollier44-cmyk/Quantum-Discord-Bot/actions/workflows/ci.yml/badge.svg)
![Docker Publish](https://github.com/kimanicollier44-cmyk/Quantum-Discord-Bot/actions/workflows/docker-publish.yml/badge.svg)

Quantum-Discord-Bot merges the **top 5 structures from each of Darion
Kellar's three chains** into ONE project, divided evenly: **3 chains × 5
divisions = 15 divisions**, every division with the same data shape, the
same helper pattern and exactly 2 checks each — no chain gets a bigger
build than another. The divisions are served through a **Discord-style
command router**: type `!quantum`, `!eth` or `!monad` and the bot answers
with that chain's five divisions, scored.

Pure Python standard library. Zero dependencies. Offline and deterministic.
**No live Discord integration** — no token is required, no gateway
connection is ever opened. The token config is names-only: `DISCORD_TOKEN`
is presence-checked from the environment if set, never required, and never
committed.

---

## 🧰 Tech Stack Badges & Full Architecture Tech Stack

### 💻 Core Programming Languages & Core Systems

- **Python 3.12** — the whole system is ONE file, `main.py` (1,352 lines),
  pure standard library: `argparse`, `hashlib`, `json`, `math`, `os`,
  `random`, `statistics`, `time`, `dataclasses`.
- **Deterministic offline bot core** — a Discord-style command router
  (`bot_reply()`) over an in-memory division registry; the same input
  always returns the same reply, byte for byte.
- **One generic engine** — all 15 divisions share an identical data shape
  (`_div()` records) and one model dispatcher; chain-specific models
  (QEC, BB84, EVM trace, parallel speedup…) plug into the same frame.
- **SIx Core layer** — Neural Core 5-state machine, sha256 hash-chained
  audit ledger, 14 HOLD gates, modality router (ported patterns from
  Darion's SIx project).
- **Council layer** — Gemini Argon 4 Extended Thinking DECIDER model
  (MAP → MODEL → STRESS → DECIDE, tighten-only, sha256 trace) and the
  BB-Botx authorised-testing-only hunt pipeline model.

### ⛓️ Web3 & Infrastructure

- **Ethereum (ETH)** — EVM execution-trace model, ABI decoding / contract
  reverse-engineering model, ERC-20 / ERC-3643 tokenization model,
  MEV-guard model, wallet approval-risk model. Verified figures only:
  mainnet chain id **1**, ~12 s blocks. **No Ethereum TPS figure is
  claimed** — none was verified, so none was invented.
- **Monad** — MonadBFT / MonadDB / optimistic parallel execution models,
  validator quorum model, x402 settle model. Verified figures only:
  **10,000 TPS, 300 ms blocks, 600 ms finality, mainnet 143,
  testnet 10143**.
- **Quantum** — surface-code QEC, teleportation, Shor period-finding,
  BB84 QKD and variational QML as local deterministic simulation models.
  No live quantum hardware.
- **Discord bot interface** — the only external surface, and it is a
  *modelled* one: an offline prefix-command router (`!quantum`, `!eth`,
  …). The bot token config is **names-only**: `DISCORD_TOKEN` is
  presence-checked from the environment if set; its value is never read
  into logic, printed, or committed. No gateway connection is opened.
- **All chain content is MODELLED** — no live chain calls, no RPC, no
  `web3`, no wallet, nothing moves money.

### ⚙️ Platform Support & Hardware Architecture

- **Any OS** that runs Python 3.12 or Docker: Linux, macOS, Windows.
- **x86_64 and ARM** — pure-Python stdlib, no compiled extensions.
- **No GPU, no network, no special hardware** required for the core:
  it runs on a laptop, a Raspberry Pi-class board, or a slim container.

### ⚡ Low-Level Infrastructure & Performance

- **O(1) routing** — the division registry is indexed by plain dicts on
  id, name, codename, chain and keyword; a route lookup is a dict hit,
  not a scan.
- **Zero network latency by design** — no network calls and no disk I/O
  in any lookup path. Local lookups are measured, not assumed:
  `latency_self_test()` over 2,000 lookups measured **mean 0.215 µs,
  p95 0.26 µs** on the build machine. No claim of literal 0.00 ms is made.
- **sha256 hash-chained audit ledger** — every cycle receipt is linked
  to the previous ledger entry; tampering breaks verification.
- **Deterministic cycle receipt** — one 15-division pass always produces
  the same receipt: `b3fc8e93afc2197f…` (mean score 81.2).

### 🛠️ DevOps & Build Tools

- **Docker** — `python:3.12-slim` image; the Dockerfile copies `main.py`,
  `README.md` and `ABOUT.txt` and runs the demo as its command.
- **pytest** — 42 tests in `tests/test_main.py` (dev-only tool; the
  runtime itself needs nothing).
- **Built-in CHECKS** — `python main.py checks` runs the full self-check
  suite: **86/86**.
- **GitHub Actions** — `ci.yml` + `docker-publish.yml` are the owner's
  paste step into `.github/workflows/` (the workflow badges above light
  up once those files are pasted and run).
- **Pillow** — used only by `make_cover.py` to generate the cover art.

### ☁️ Cloud Providers

- **NONE.** No cloud providers, no hosted APIs, no SaaS dependencies.
  The core runs fully offline and local. Discord is the only external
  surface, and only in modelled form — a live gateway connection would
  be a separate future step taken by the owner with their own token on
  their own machine.

---

## Architecture

```mermaid
flowchart TB
    SIX["SIx CORE — Neural Core state machine<br/>IDLE → LISTENING → THINKING → RESPONDING → LEARNING<br/>14 HOLD gates · hash-chained audit ledger · modality router"]
    COUNCIL["COUNCIL — Gemini Argon 4 DECIDER<br/>MAP → MODEL → STRESS → DECIDE · tiers 2048/8192/32768 · tighten-only · sha256 trace"]
    HUNT["BB-BOTX HUNT LAYER — authorised-testing-only<br/>scope check → recon model → triage → report (UNFILED draft)<br/>stack: CloudBase-RE + AegisShellX + Deconstruction + Monad-Vul-X"]
    BOT["DISCORD BOT ROUTER — !quantum · !eth · !monad<br/>!division · !cycle · !latency · !six · !bbbotx · !argon · !checks · !demo<br/>names-only token config · no live gateway"]
    R["O(1) ROUTER — dict indexes by id / name / codename / chain / keyword"]
    Q["QUANTUM<br/>01-05 · offline simulation models"]
    E["ETHEREUM (ETH)<br/>06-10 · mainnet 1 · ~12 s blocks · EVM"]
    MO["MONAD (MON)<br/>11-15 · 10,000 TPS · 300 ms blocks · 600 ms finality"]
    SIX --> BOT
    COUNCIL --> BOT
    HUNT --> R
    BOT --> R
    R --> Q & E & MO
```

The core is a local in-memory registry. Lookups are plain dict hits by id,
name, codename and chain — **zero network latency** by design (no network
calls, no disk I/O in lookup paths), with measured microsecond local
lookups (`latency` mode runs the self-test; it never claims literally
0.00 ms).

## The 15 divisions

| # | Division | Chain | Purpose |
|---|----------|-------|---------|
| 01 | QuantumErrorCorrection-Lab | Quantum | QEC, surface-code error correction model |
| 02 | QuantumTeleportation-Lab | Quantum | Teleportation protocol model |
| 03 | QuantumShor-Lab | Quantum | Shor factoring / period-finding model |
| 04 | QKD-Lab | Quantum | Quantum key distribution (BB84) model |
| 05 | QuantumMachineLearning-Lab | Quantum | QML / variational circuit model |
| 06 | EVM-Execution | Ethereum (ETH) | EVM opcode / execution trace model |
| 07 | ABI-RE | Ethereum (ETH) | ABI decoding / contract reverse-engineering model |
| 08 | ERC-Tokenization | Ethereum (ETH) | ERC-20 / ERC-3643 token + transfer-rule model |
| 09 | MEV-Guard | Ethereum (ETH) | MEV / sandwich protection model |
| 10 | WalletGuard | Ethereum (ETH) | Wallet signing / approval-risk model |
| 11 | MoNAD-MATRIX | Monad (MON) | One-bubble ASI matrix model |
| 12 | Mon-Ultra-Matrix | Monad (MON) | Monad RE lab model |
| 13 | Monad-Ultra-Infinite-Matrix | Monad (MON) | Unified infinite matrix model |
| 14 | Omni-Agent-TraderX | Monad (MON) | Monad agent / x402 settle model |
| 15 | ParallelExec-Lab | Monad (MON) | Monad optimistic parallel execution model |

The Quantum lane is Darion's real labs, the ETH lane comes from his
EVM/Tokenization-RE work, and the Monad lane is his real Monad builds.

---

## What this does? — Step-by-step

A full run, end to end, with real output from the shipped code.

**Step 1 — List the whole fleet.** One command shows all 15 divisions,
grouped by chain:

```bash
python main.py divisions
```

```text
QUANTUM-DISCORD-BOT — 15 divisions, 3 chains x top 5, evenly divided

[Quantum]
  01 QuantumErrorCorrection-Lab         QEC, surface-code error correction model
  02 QuantumTeleportation-Lab           Teleportation protocol model
  03 QuantumShor-Lab                    Shor factoring / period-finding model
  04 QKD-Lab                            Quantum key distribution (BB84) model
  05 QuantumMachineLearning-Lab         QML / variational circuit model
  ...
```

**Step 2 — Route a question in O(1).** The keyword router resolves a
plain-language query to a division through the dict indexes:

```bash
python main.py route "shor factoring"
```

```text
03 QuantumShor-Lab (QSHOR) — Quantum
Purpose: Shor factoring / period-finding model
Model: quantum simulation model | Focus: shor period-finding
Inputs: integer to factor, base -> Outputs: period, factor pair
Key metric: period found = 80 (STRONG)
```

**Step 3 — Inspect one division in detail:**

```bash
python main.py division 7
```

```text
07 ABI-RE (ABIRE) — Ethereum (ETH)
Purpose: ABI decoding / contract reverse-engineering model
Model: contract analysis model | Focus: abi decoding
Inputs: calldata hex, abi fragment -> Outputs: decoded call, selector match
Key metric: selector match score = 82 (STRONG)
```

**Step 4 — Ask the bot, Discord-style.** The prefix router answers the
way it would in a Discord channel — offline, no token, no gateway:

```bash
python main.py bot "!quantum"
```

```text
Quantum — mean score 81
  01 QuantumErrorCorrection-Lab         logical error rate: 86 (STRONG)
  02 QuantumTeleportation-Lab           teleportation fidelity: 87 (STRONG)
  03 QuantumShor-Lab                    period found: 80 (STRONG)
  04 QKD-Lab                            qber percent: 79 (STEADY)
  05 QuantumMachineLearning-Lab         variational class score: 73 (STEADY)
```

**Step 5 — Run one full cycle.** The SIx Neural Core walks
THINKING → RESPONDING → LEARNING, all 15 divisions are scored in id
order, and the receipt is appended to the hash-chained audit ledger:

```bash
python main.py cycle
```

```text
Quantum-Discord-Bot cycle: 15 divisions in id order, mean score 81.2, receipt sha256 b3fc8e93afc2197fd7d09d6151d87a2ca05007fe05f8f3cd926bc6a38767b95a
```

Run it again — you get the identical receipt. That is the determinism
guarantee the whole system is built on.

**Step 6 — Prove the latency claim.** The self-test times 2,000 local
registry lookups:

```bash
python main.py latency
```

```json
{
  "lookups": 2000,
  "mean_us": 0.215,
  "p95_us": 0.26,
  "note": "zero network latency — local in-memory core, measured microsecond lookups"
}
```

**Step 7 — Run a BB-Botx hunt (model).** The hunt layer scope-checks the
target against the 15 divisions, runs its recon model, triages, and
drafts a report — which stays **UNFILED**:

```bash
python main.py bbbotx
```

```text
BB-BOTX — security / hunt layer beside the SIx core
Pipeline: scope check -> recon model -> triage -> report
Sample hunt (offline model): WalletGuard — stages scope check -> recon model -> triage -> report; triage LOW (priority 11); report: [DRAFT — UNFILED] WalletGuard hunt report
```

**Step 8 — Get the council verdict.** The Argon DECIDER grades the cycle
MAP → MODEL → STRESS → DECIDE and signs it with a sha256 trace:

```bash
python main.py council
```

```text
QUANTUM-DISCORD-BOT COUNCIL — SIx core + BB-Botx + Argon DECIDER
SIx core: rests at IDLE, ledger verified True, 14 HOLD gates
BB-Botx hunt layer: pipeline scope check -> recon model -> triage -> report; sample hunt COMPLETE, report filed: False
Argon DECIDER: base PROCEED -> verdict PROCEED (tier 32768, tighten-only)
Trace sha256: 07a2b69c4831f727f743c169aef546c3fa72651fc0c63fda42f8b77174b82f59
```

**Step 9 — Verify everything.** The built-in suite re-checks the whole
system — registry shape, router, models, ledger, gates, decider:

```bash
python main.py checks
# CHECKS 86/86

python -m pytest -q
# 42 passed
```

---

## Flowchart diagram per script

### `main.py` — the whole system (1,352 lines)

```mermaid
flowchart TB
    CLI["main() — argparse: divisions / chain / division / route / cycle / latency / bot / six / bbbotx / council / argon / checks / demo"]
    REG["DIVISIONS registry — 15 _div records, identical shape"]
    IDX["O(1) indexes — by id / name / codename / chain / keyword"]
    ENG["Generic engine — division_model() + chain_model()"]
    MODELS["Chain models — QEC, teleport, Shor, BB84, QML, EVM trace, ABI selector, ERC transfer, MEV, wallet risk, quorum, parallel speedup, x402"]
    BOTR["bot_reply() — Discord-style prefix router, 11 commands"]
    SIXC["SIx Core — NeuralCore state machine + AuditLedger + 14 HOLD gates"]
    HUNTL["BB-Botx hunt — scope, recon, triage, report (UNFILED)"]
    ARGON["Argon DECIDER — MAP, MODEL, STRESS, DECIDE + sha256 trace"]
    CYCLE["qem_cycle() — 15 divisions in id order + sha256 receipt"]
    CHK["run_checks() — 86 checks"]
    CLI --> REG --> IDX --> ENG --> MODELS
    CLI --> BOTR --> IDX
    CLI --> SIXC --> CYCLE --> ENG
    CYCLE --> ARGON
    CLI --> HUNTL --> IDX
    CLI --> CHK --> REG
```

### `tests/test_main.py` — pytest suite (243 lines, 42 tests)

```mermaid
flowchart LR
    T1["Registry — counts, exact names, equal shape, O(1) indexes"]
    T2["Router — one hit per chain, latency sanity"]
    T3["Cycle — receipt deterministic, chain renders"]
    T4["Models — spines carry verified figures only, model spot checks"]
    T5["Bot — all 11 commands registered, replies, unknown = help, no token needed, token value never leaks"]
    T6["SIx — legal walk, illegal raises, ledger verifies, tamper fails, gates + fleet snapshot"]
    T7["BB-Botx — stack facts, in-scope hunt completes unfiled, out-of-scope + gated refused"]
    T8["Argon — tier mapping, tighten-only, stress controls, trace deterministic, gates force HOLD"]
    T9["run_checks() — full pass asserted"]
    T1 --> T2 --> T3 --> T4 --> T5 --> T6 --> T7 --> T8 --> T9
```

### `conftest.py` — pytest bootstrap (4 lines)

```mermaid
flowchart LR
    A["pytest starts at repo root"] --> B["conftest.py loads"]
    B --> C["sys.path.insert(0, repo root)"]
    C --> D["tests can 'import main' from any cwd"]
```

### `make_cover.py` — PIL cover generator (121 lines)

```mermaid
flowchart LR
    A["Seeded RNG (20261127)"] --> B["Dark grid + star field, 2736x912"]
    B --> C["Discord chat bubble + Q / E / M chain orbs"]
    C --> D["Title block + layer line"]
    D --> E["Chain chips x5 + command chips"]
    E --> F["assets/cover.png"]
```

### `Dockerfile` — build flow

```mermaid
flowchart LR
    A["FROM python:3.12-slim"] --> B["WORKDIR /app"]
    B --> C["COPY main.py"]
    C --> D["COPY README.md + ABOUT.txt"]
    D --> E["CMD python main.py — the demo"]
```

### `docs/ARCHITECTURE.md` — full architecture document (397 lines)

```mermaid
flowchart TB
    A["1. System overview + layer stack"]
    B["2. The 15 divisions + generic engine + routing"]
    C["3. Chain spines — verified figures only"]
    D["4. SIx Core layer"]
    E["5. BB-Botx security / hunt layer"]
    F["6. Council — Gemini Argon 4 DECIDER"]
    G["7. Discord bot router"]
    H["8. Verification built in"]
    I["9. Honest scope"]
    J["10. Complete project tree"]
    K["11. Flowchart per script"]
    A --> B --> C --> D --> E --> F --> G --> H --> I --> J --> K
```

---

## SIx Core

Merged from Darion's real SIx project (kimanicollier44-cmyk/SIx):

- **45 Python modules** in `src/` — router, classifier, audit, fleet and
  neural core groups (sample modules: `neural_router.py`, `app_gateway.py`,
  `neural_core_interface.py`, `ledger_audit_logger.py`,
  `docker_fleet_registry.py`).
- **Neural Core state machine**: IDLE / LISTENING / THINKING / RESPONDING /
  LEARNING with the exact legal transition map — illegal transitions raise.
  `route_query()` runs LISTENING→THINKING→RESPONDING; `run_cycle()` runs
  THINKING, then LEARNING appends the cycle receipt to the ledger, and the
  core rests at IDLE.
- **Hash-chained audit ledger** (SIx ledger pattern): every cycle receipt
  is sha256-linked to the previous entry; `verify_ledger()` proves the
  chain and a tampered entry fails verification.
- **14 HOLD gates** form the gate layer (count grounded in SIx; the gate
  names in this build are modelled generically and labelled as modelled).
- **Router rules**: classify by modality (text / vision / audio / sensor /
  multimodal) → safety_blocked / neuromorphic_fast / local_slm / frontier.
- **Fleet registry snapshot**: 40 Docker images, 37 LIVE, 2,262 pulls,
  3 pending — **snapshot dated 2026-11-17**, frozen counts, never live.

Run `python main.py six` (or `core`) to render the core layer.

## BB-Botx — Security / Hunt Layer

Merged from Darion's real BB-Botx project (kimanicollier44-cmyk/BB-Botx),
whose stack merged **CloudBase-RE + AegisShellX + Deconstruction +
Monad-Vul-X** as `bbbotx/stack`. Modelled here beside the SIx core as an
**authorised-testing-only hunt pipeline** over the 15 divisions:

**scope check → recon model → triage → report**

- **Scope check**: only the 15 Quantum-Discord-Bot divisions are in scope;
  any other target is refused (`OUT_OF_SCOPE`).
- **Recon model / triage**: deterministic offline models over the target
  division's own score — no live scanning, no probing, no exploits.
- **Report**: an **UNFILED draft** only. Nothing is submitted anywhere.
- Any requested live action that hits an SIx HOLD gate (e.g.
  `exploit_execution`) forces the hunt to **HOLD**.

Run `python main.py bbbotx` (or `hunt`) for the layer, or
`python main.py bbbotx walletguard` for a sample hunt on one division.
The pipeline stages, stack provenance and scope rule are grounded in
BB-Botx; the per-division recon/triage numbers are local models and are
labelled as such.

## Council — Gemini Argon 4 Extended Thinking (DECIDER)

The council layer sits beside the SIx core, above the bot router and the
15 divisions. The seat is names-only and offline — no live model call is
ever made.

- **Gemini Argon 4 Extended Thinking — the DECIDER seat** (engine pattern
  `gemini-2.5-pro`): pipeline **MAP → MODEL → STRESS → DECIDE** over a
  Quantum-Discord-Bot cycle. Thinking tiers by stakes: standard **2048**,
  high **8192**, final **32768**. **Tighten-only**: the decider may only
  move a verdict PROCEED → CAUTION → HOLD, never loosen one, never raise a
  score, and never override an SIx HOLD gate — a requested action blocked
  by an SIx gate forces the council verdict to **HOLD** regardless of
  scores. Every decision carries a **sha256 trace hash** (deterministic:
  same cycle, same hash). The base grade comes from the cycle mean score
  (≥ 80 PROCEED, ≥ 65 CAUTION, else HOLD); STRESS runs negative controls
  (a loosen attempt and a score-raise attempt, both rejected — proven in
  checks).

Run `python main.py council` for the full picture (SIx core state +
BB-Botx status + Argon verdict + trace) and `python main.py argon`
(alias `decider`) for the DECIDER alone.

## Discord bot commands

The bot router mirrors Discord slash/prefix commands. Every command is
deterministic: the same command string always returns the same reply.

| Command | Reply |
|---------|-------|
| `!quantum` | Quantum chain: the top 5 quantum divisions, scored |
| `!eth` | Ethereum chain: the top 5 ETH divisions, scored |
| `!monad` | Monad chain: the top 5 Monad divisions, scored |
| `!division <id-or-codename>` | One division in detail — e.g. `!division 8`, `!division qkd` |
| `!cycle` | One deterministic 15-division pass + sha256 receipt |
| `!latency` | Local O(1) lookup self-test, in microseconds |
| `!six` | SIx core layer: Neural Core states, HOLD gates, ledger |
| `!bbbotx` | BB-Botx hunt layer: authorised-testing-only pipeline model |
| `!argon` | Gemini Argon 4 DECIDER: verdict + sha256 trace (tighten-only) |
| `!checks` | Full CHECKS run summary |
| `!demo` | The bot demo: all 15 divisions + cycle receipt |

Unknown commands (and messages without the `!` prefix) return the help
text listing all 11 commands.

```bash
python main.py bot "!quantum"
python main.py bot "!division erctoken"
python main.py bot "!cycle"
```

## Commands

```bash
python main.py              # demo
python main.py divisions    # all 15 divisions
python main.py chain eth    # one chain, scored (quantum | eth | monad)
python main.py division 8   # one division by id, name or codename
python main.py route "surface code"   # O(1) keyword routing
python main.py cycle        # one deterministic 15-division pass + sha256 receipt
python main.py latency      # local lookup self-test (microseconds)
python main.py bot "!monad" # Discord-style bot router
python main.py six          # SIx core layer (alias: core)
python main.py bbbotx       # BB-Botx hunt layer (alias: hunt)
python main.py council      # council: SIx core + BB-Botx + Argon verdict
python main.py argon        # Gemini Argon 4 DECIDER (alias: decider)
python main.py checks       # full CHECKS run
```

---

## Why is this cool? — 10 reasons

1. **Three chains, one bot.** Quantum, Ethereum and Monad — 15 of Darion's
   top structures — answer through a single command router instead of
   15 separate repos.
2. **Perfectly even division.** 3 × 5, identical data shape, identical
   helper pattern, exactly 2 checks per division. No lane is a
   second-class citizen.
3. **It feels like Discord without Discord.** The full prefix-command
   experience — `!quantum`, `!cycle`, `!checks` — with zero gateway,
   zero token, zero network.
4. **Deterministic to the hash.** Run the cycle a thousand times, get
   the same sha256 receipt a thousand times. Every demo is reproducible.
5. **Microsecond routing.** O(1) dict-index lookups measured at ~0.2 µs —
   the bot's "zero latency" is a measurement, not a slogan.
6. **A real core, not a script.** The SIx Neural Core state machine,
   hash-chained ledger and 14 HOLD gates give the bot an operating
   discipline most bots never have.
7. **A decider that can only say no.** The Argon DECIDER is tighten-only
   by construction — it can harden a verdict, never sweeten one. That
   asymmetry is the safety feature.
8. **Hunting with the brakes welded on.** The BB-Botx layer models a
   full bug-bounty pipeline — scope, recon, triage, report — that
   physically cannot file, scan, or exploit anything.
9. **Zero dependencies, forever.** Pure stdlib means nothing to install,
   nothing to break, nothing to supply-chain. It will run in ten years
   exactly as it runs today.
10. **Auditable end to end.** Ledger chain, decision traces, 86 built-in
    checks and 42 tests — every claim this README makes, the code
    re-proves on demand.

## What problems this solves? — 10 problems, 10 solutions

1. **Problem:** Darion's quantum, ETH and Monad work lives in dozens of
   separate repos — there is no single place to query all of it.
   **Solution:** one registry merging the top 5 of each chain into
   15 divisions behind one router.
2. **Problem:** Demo bots need a live Discord token and gateway, so they
   can't be shown, tested, or shipped safely.
   **Solution:** an offline prefix-command router with identical reply
   behaviour and names-only token config — nothing to leak, ever.
3. **Problem:** Merged projects grow unevenly; the favourite lane gets
   10 features, the others get stubs.
   **Solution:** an enforced even-division contract — same shape, same
   helpers, exactly 2 checks per division, balance proven by tests.
4. **Problem:** "Fast" routing claims are usually marketing.
   **Solution:** O(1) dict indexes plus a built-in latency self-test
   that prints the measured microseconds.
5. **Problem:** Bot demos give different answers every run, so nothing
   can be verified or compared.
   **Solution:** fully deterministic models — same input, same output,
   same sha256 cycle receipt, every time.
6. **Problem:** AI deciders can be talked into loosening a safety
   verdict.
   **Solution:** a tighten-only DECIDER — verdicts can only move
   PROCEED → CAUTION → HOLD, and SIx HOLD gates force HOLD outright.
7. **Problem:** Security tooling drifts from authorised testing into
   live scanning and filing.
   **Solution:** the BB-Botx layer is scope-locked to the 15 local
   divisions, offline-only, and its report stage returns an UNFILED
   draft by design.
8. **Problem:** No audit trail — after a run, nobody can prove what the
   system did.
   **Solution:** a sha256 hash-chained ledger for cycle receipts and a
   sha256 trace on every council decision; tampering fails verification.
9. **Problem:** Dependency rot — `pip install` breaks, packages vanish,
   bots die.
   **Solution:** zero runtime dependencies; Python 3.12 stdlib only,
   plus a slim Docker image for a frozen environment.
10. **Problem:** Chain figures online are a soup of rumours and invented
    TPS numbers.
    **Solution:** verified figures only, labelled as models — Monad's
    real 10,000 TPS / 300 ms / 600 ms, Ethereum's chain id 1 / ~12 s,
    and no ETH TPS claimed at all because none was verified.

---

## How to install this? — Step by step

**Step 1 — Get the code.**

```bash
git clone https://github.com/kimanicollier44-cmyk/Quantum-Discord-Bot.git
cd Quantum-Discord-Bot
```

**Step 2 — Check your Python.** You need Python 3.12 or newer. Nothing
else — there are no packages to install for the runtime.

```bash
python --version   # 3.12.x or newer
```

**Step 3 — Run the demo.** This is the whole system in one pass: all
15 divisions, the SIx core, the BB-Botx sample hunt and the council
verdict.

```bash
python main.py
```

**Step 4 — Talk to the bot.** Use the Discord-style router exactly as
you would in a channel:

```bash
python main.py bot "!quantum"
python main.py bot "!division qkd"
python main.py bot "!cycle"
python main.py bot "!checks"
```

**Step 5 — Explore the layers directly.**

```bash
python main.py divisions     # the 15 divisions
python main.py six           # SIx core layer
python main.py bbbotx        # BB-Botx hunt layer (model)
python main.py council       # SIx + BB-Botx + Argon verdict
python main.py latency       # measured lookup latency
```

**Step 6 — (Optional) run the test suite.** pytest is the only
dev tool; install it only if you want the tests:

```bash
pip install pytest
python -m pytest -q   # 42 passed
python main.py checks # CHECKS 86/86
```

**Step 7 — (Optional) run it in Docker.**

```bash
docker build -t quantum-discord-bot .
docker run --rm quantum-discord-bot
```

**Step 8 — (Optional) bot token, names-only.** The shipped core never
needs a token and never opens a Discord connection. If a future live
gateway step is built, the owner would set the environment variable
the code presence-checks — `DISCORD_TOKEN` — on their own machine.
Never commit a token value to this repo.

## Requirements

- **Python 3.12+** — standard library only.
- **Zero runtime dependencies** — no `discord.py`, no `web3`, no network
  clients of any kind.
- **pytest** — dev/test only, for `tests/test_main.py`.
- **Pillow** — only for regenerating the cover (`make_cover.py`).
- **Docker** — optional, for the slim container run.

---

## FULL project structure tree

```text
Quantum-Discord-Bot/
├── main.py                  # the whole system (1,352 lines): registry, engine,
│                            #   chain models, bot router, SIx core, BB-Botx, Argon
├── tests/
│   └── test_main.py         # pytest suite (243 lines, 42 tests)
├── conftest.py              # pytest bootstrap: puts the repo root on sys.path
├── make_cover.py            # PIL cover generator (121 lines) -> assets/cover.png
├── Dockerfile               # python:3.12-slim, CMD runs the demo
├── requirements.txt         # no runtime dependencies (notes only)
├── README.md                # this file
├── ABOUT.txt                # exactly-350-character repo description
├── .gitignore               # __pycache__ / .pytest_cache
├── assets/
│   └── cover.png            # 2736x912 cover (owner-uploaded binary)
├── docs/
│   ├── ARCHITECTURE.md      # full architecture document (397 lines)
│   └── Quantum-Discord-Bot-Architecture.pdf   # 10-page architecture PDF (owner-uploaded binary)
└── .github/
    └── workflows/           # owner-pasted (GitHub App cannot write workflows)
        ├── ci.yml
        └── docker-publish.yml
```

---

## Honest scope

- Every division is an **offline model** — catalog data, deterministic
  computations and simulators. Nothing calls a live vendor, chain, cloud,
  Discord gateway or model API, and nothing moves money. The x402 settle
  in Omni-Agent-TraderX is a settle *model*; the ABI selector in ABI-RE is
  a sha256 *model* selector (live Ethereum uses keccak-256) and is
  labelled as such.
- The council seat is an **offline model too**: the Argon DECIDER is a
  deterministic local decision model under a names-only seat label (no
  Gemini API call — the key is presence-checked by name only, its value
  never read).
- The BB-Botx layer is a **pipeline model, not a hunter**: it never scans
  a live target, never executes an exploit and never files a report —
  its report stage returns an unfiled draft, its scope is the 15 local
  divisions only, and SIx HOLD gates block every live action it is asked
  for. BB-Botx's stack provenance (the four merged projects and the
  `bbbotx/stack` path) is grounded; the recon/triage numbers are models.
- The SIx fleet numbers are a **snapshot dated 2026-11-17**, not live
  Docker Hub counts, and the 14 HOLD gate names are modelled generically
  (the count is grounded in SIx; a name list is not claimed as SIx's own).
- **No live Discord token**: `DISCORD_TOKEN` is read from the environment
  by name only, as a presence check. It is never required to run anything,
  its value is never printed or used in logic, and it is never committed.
  Wiring this router to a real Discord gateway is a separate, future step
  that would need Darion's own token on his own machine.
- **Quantum means offline simulation models only** — surface-code QEC,
  teleportation, Shor period-finding, BB84 and variational QML as local
  deterministic models. No live quantum hardware is claimed or used.
- **Zero latency means zero NETWORK latency**: the core is local and
  in-memory; local lookups are measured in microseconds and reported
  honestly by `latency_self_test()`. No claim of literal 0.00 ms is made.
- Monad figures are the verified ones only: 10,000 TPS, 300 ms blocks,
  600 ms finality, mainnet 143, testnet 10143, MonadBFT, MonadDB,
  optimistic parallel execution.
- Ethereum figures are the verified ones only: mainnet chain id 1,
  ~12 s blocks, EVM, ERC-20 / ERC-3643. **No Ethereum TPS figure is
  claimed** — none was verified, so none was invented.

By Darion Kellar.
