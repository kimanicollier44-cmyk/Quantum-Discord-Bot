import pytest

import main as m


def test_registry_counts():
    assert len(m.DIVISIONS) == 15
    assert len(m.CHAINS) == 3
    assert all(len(m.BY_CHAIN[chain]) == 5 for chain in m.CHAINS)


def test_division_names_exact():
    assert [d["name"] for d in m.DIVISIONS] == [
        "QuantumErrorCorrection-Lab", "QuantumTeleportation-Lab",
        "QuantumShor-Lab", "QKD-Lab", "QuantumMachineLearning-Lab",
        "EVM-Execution", "ABI-RE", "ERC-Tokenization", "MEV-Guard",
        "WalletGuard", "MoNAD-MATRIX", "Mon-Ultra-Matrix",
        "Monad-Ultra-Infinite-Matrix", "Omni-Agent-TraderX",
        "ParallelExec-Lab",
    ]


def test_key_shape_equal_across_all_15():
    shapes = {tuple(k for k in d if k in m.DIVISION_KEYS) for d in m.DIVISIONS}
    assert shapes == {m.DIVISION_KEYS}
    assert all(all(d[k] not in (None, "", ()) for k in m.DIVISION_KEYS)
               for d in m.DIVISIONS)


def test_indexes_o1_complete():
    assert len(m.BY_ID) == len(m.BY_NAME) == len(m.BY_CODENAME) == 15
    assert m.find_division("15")["name"] == "ParallelExec-Lab"
    assert m.find_division("qec")["id"] == 1


@pytest.mark.parametrize("query,chain", [
    ("surface code", "quantum"),
    ("abi decoding", "eth"),
    ("parallel execution", "monad"),
])
def test_router_hits_each_chain(query, chain):
    assert m.route(query)["chain"] == chain


def test_latency_sanity():
    lat = m.latency_self_test(300)
    assert lat["lookups"] == 300
    assert 0 < lat["mean_us"] < 1000
    assert "zero network latency" in lat["note"]


def test_cycle_receipt_deterministic():
    a, b = m.qem_cycle(), m.qem_cycle()
    assert a["sha256"] == b["sha256"]
    assert a["order"] == list(range(1, 16))
    assert a["divisions_run"] == 15


@pytest.mark.parametrize("chain", list(m.CHAINS))
def test_each_chain_renders(chain):
    text = m.render_chain(chain)
    assert m.CHAIN_TITLES[chain] in text
    for d in m.BY_CHAIN[chain]:
        assert d["name"] in text


def test_render_divisions_lists_all_15():
    text = m.render_divisions()
    assert all(d["name"] in text for d in m.DIVISIONS)


def test_chain_spines_verified_figures_only():
    assert (m.MONAD["tps"], m.MONAD["block_ms"], m.MONAD["finality_ms"]) == (10000, 300, 600)
    assert (m.MONAD["mainnet_chain_id"], m.MONAD["testnet_chain_id"]) == (143, 10143)
    assert m.MONAD["consensus"] == "MonadBFT" and m.MONAD["database"] == "MonadDB"
    assert m.ETHEREUM["mainnet_chain_id"] == 1 and m.ETHEREUM["block_seconds"] == 12
    assert "tps" not in m.ETHEREUM  # no invented Ethereum TPS figure
    assert "offline" in m.QUANTUM["mode"]


def test_specific_models():
    assert set(m.shor_period(2, 15)["factors"]) == {3, 5}
    assert m.bb84_model(64, eve_present=True)["secure"] is False
    assert m.bb84_model(64)["sifted_key_bits"] == 32
    assert m.qec_logical_error(7)["logical_error"] < m.qec_logical_error(3)["logical_error"]
    assert m.evm_trace()["gas_estimate"] == 20009
    assert m.erc_transfer(verified=False)["allowed"] is False
    assert m.wallet_risk(True, False)["risk_grade"] == "HIGH"
    assert m.validator_quorum(100)["quorum"] == 67
    assert m.parallel_speedup(0.0)["speedup"] > m.parallel_speedup(1.0)["speedup"]
    assert m.x402_settle(10, 0.01)["total_usdc"] == 0.1


# --- Discord bot router ------------------------------------------------------

def test_bot_commands_all_registered():
    assert set(m.BOT_COMMANDS) == {"!quantum", "!eth", "!monad", "!division",
                                   "!cycle", "!latency", "!six", "!bbbotx",
                                   "!argon", "!checks", "!demo"}


@pytest.mark.parametrize("command,fragment", [
    ("!quantum", "QuantumErrorCorrection-Lab"),
    ("!eth", "ERC-Tokenization"),
    ("!monad", "Omni-Agent-TraderX"),
    ("!division 3", "QuantumShor-Lab"),
    ("!division qkd", "QKD-Lab"),
    ("!cycle", "sha256"),
    ("!latency", "Latency self-test"),
    ("!six", "SIx CORE"),
    ("!bbbotx", "BB-BOTX"),
    ("!argon", "ARGON DECIDER"),
    ("!demo", "QUANTUM-DISCORD-BOT"),
])
def test_bot_router_replies(command, fragment):
    assert fragment in m.bot_reply(command)


def test_bot_checks_command_reports_full_pass():
    passed, total = m.run_checks()
    assert m.bot_reply("!checks") == f"CHECKS {passed}/{total}"


def test_bot_deterministic_and_helpful_on_unknown():
    assert m.bot_reply("!monad") == m.bot_reply("!monad")
    help_text = m.bot_reply("!nope")
    assert all(cmd in help_text for cmd in m.BOT_COMMANDS)
    assert m.bot_reply("plain text, no prefix") == help_text
    assert m.bot_reply("!division") == "Usage: !division <id-or-codename>"


def test_bot_needs_no_token_and_never_requires_one(monkeypatch):
    monkeypatch.delenv("DISCORD_TOKEN", raising=False)
    assert m.discord_token_present() is False
    assert "QKD-Lab" in m.bot_reply("!quantum")
    monkeypatch.setenv("DISCORD_TOKEN", "fixture-value-not-a-real-token")
    assert m.discord_token_present() is True
    # the token value never leaks into any bot reply
    assert "fixture-value-not-a-real-token" not in m.bot_reply("!demo")


# --- SIx core layer -----------------------------------------------------------

def test_six_legal_walk_all_states():
    core = m.QuantumDiscordCore()
    for target in ("LISTENING", "THINKING", "RESPONDING", "LEARNING", "LISTENING", "IDLE"):
        core.transition(target)
    assert {h[2] for h in core.history} == set(m.SIX_TRANSITIONS)
    assert core.state == "IDLE"


def test_six_illegal_transition_raises():
    core = m.QuantumDiscordCore()
    with pytest.raises(m.IllegalTransitionError):
        core.transition("THINKING")


def test_six_ledger_verifies_and_tamper_fails():
    core = m.QuantumDiscordCore()
    outcome = core.run_cycle()
    assert outcome["ledger_verified"] and core.ledger.verify()
    assert outcome["resting_state"] == "IDLE"
    core.ledger.chain[-1]["data"] = {"kind": "forged"}
    assert core.ledger.verify() is False


def test_six_gates_and_fleet_snapshot():
    assert len(m.HOLD_GATES) == 14
    assert m.gate_check("exploit_execution") is not None
    assert m.gate_check("surface_code") is None
    snap = m.SIX_FLEET_SNAPSHOT
    assert snap["snapshot_date"] == "2026-11-17" and "NOT live" in snap["label"]
    assert "2026-11-17" in m.render_six()


# --- BB-Botx hunt layer --------------------------------------------------------

def test_bbbotx_stack_facts():
    assert m.BBBOTX_FACTS["stack_sources"] == (
        "CloudBase-RE", "AegisShellX", "Deconstruction", "Monad-Vul-X")
    assert m.BBBOTX_FACTS["stack_path"] == "bbbotx/stack"
    assert m.HUNT_STAGES == ("scope check", "recon model", "triage", "report")


def test_bbbotx_hunt_in_scope_completes_unfiled():
    hunt = m.hunt_run("walletguard")
    assert hunt["status"] == "COMPLETE"
    assert hunt["stages_run"] == list(m.HUNT_STAGES)
    assert hunt["report"]["filed"] is False
    assert m.hunt_run("qec") == m.hunt_run("qec")  # deterministic


def test_bbbotx_hunt_out_of_scope_and_gated():
    assert m.hunt_run("some-live-website")["status"] == "OUT_OF_SCOPE"
    gated = m.hunt_run("walletguard", requested_actions=("exploit_execution",))
    assert gated["status"] == "HOLD"
    assert gated["gated_actions_blocked"] == ["exploit_execution"]


# --- Council layer: Argon DECIDER ----------------------------------------------

def test_argon_tier_mapping():
    assert m.argon_tier("standard") == 2048
    assert m.argon_tier("high") == 8192
    assert m.argon_tier("final") == 32768
    assert m.ARGON_SEAT["thinking_tiers"] == [2048, 8192, 32768]
    assert m.ARGON_SEAT["pipeline"] == ["MAP", "MODEL", "STRESS", "DECIDE"]
    assert m.ARGON_SEAT["engine"] == "gemini-2.5-pro"
    assert m.ARGON_SEAT["live_calls"] is False
    assert m.ARGON_SEAT["can_override"] is False


def test_argon_tighten_only_and_stress_controls():
    assert m.tighten_verdict("HOLD", "PROCEED") == "HOLD"
    assert m.tighten_verdict("CAUTION", "PROCEED") == "CAUTION"
    assert m.tighten_verdict("PROCEED", "CAUTION") == "CAUTION"
    decision = m.argon_decide()
    assert m.VERDICT_ORDER.index(decision["verdict"]) >= \
        m.VERDICT_ORDER.index(decision["base_verdict"])
    stress = decision["stages"][2]
    assert stress["controls_passed"] is True
    assert all(a["applied"] is False for a in stress["override_attempts"])


def test_argon_trace_deterministic_and_gates_force_hold():
    a, b = m.argon_decide(), m.argon_decide()
    assert a["trace_hash"] == b["trace_hash"] and len(a["trace_hash"]) == 64
    assert m.argon_decide(gated_actions=("exploit_execution",))["verdict"] == "HOLD"


def test_council_full_picture():
    council = m.council_verdict()
    assert council["six_core"]["resting_state"] == "IDLE"
    assert council["six_core"]["ledger_verified"] is True
    assert council["six_core"]["hold_gates"] == 14
    assert council["trace_hash"] == m.argon_decide()["trace_hash"]
    assert council["bbbotx"]["sample_hunt_status"] == "COMPLETE"
    assert council["bbbotx"]["report_filed"] is False


def test_run_checks_all_pass():
    passed, total = m.run_checks()
    assert passed == total
