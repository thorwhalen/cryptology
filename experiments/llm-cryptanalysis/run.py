"""How well do AI models break small classical ciphers? Make the ciphers, run the grid, summarise.

One script, three commands::

    python run.py make                 # writes ciphers.json from the plaintexts and keys below
    python run.py run [--only TEXT]    # runs every missing trial of the grid, appends to results.jsonl
    python run.py summarize            # writes summary.csv and summary.md from results.jsonl

A trial is one (model configuration, setup, cipher, repeat). ``run`` skips trials already
in ``results.jsonl``, so it resumes after an interruption. Claude runs through the Claude
Code CLI (``claude -p``) on a subscription, never an API key; Gemini and OpenAI run through
their APIs with ``aix`` (the fleet's facade over LiteLLM; tool runs use ``aix.run_with_tools``
with a local Python interpreter, where ``cribs`` is importable), under a budget guard that refuses any call whose worst case would take the
notional total past ``--budget`` (7 USD by default). No key is ever written anywhere.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
CIPHERS_PATH = HERE / "ciphers.json"
PROMPTS_PATH = HERE / "prompts.json"
RESULTS_PATH = HERE / "results.jsonl"
SIDE_PATH = HERE / "results-chat-claude-code-prompt.jsonl"  # first Claude chat runs, agent system prompt
SKILL_PATH = HERE / "codebreaker-skill.md"
DEFAULT_WORKDIR = Path.home() / ".cache" / "llm-cryptanalysis"  # under $HOME: the fleet's python, with cribs
SOLVED_AT = 0.9
SETUP_ORDER = ("bare", "vocab", "tools", "tools_cribs", "tools_skill")
HARD = ("columnar", "vigenere_blocks", "substitution_blocks")  # no word breaks, added second
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# --------------------------------------------------------------------------------------
# The ciphers: our own short plaintexts, never competition text.
# --------------------------------------------------------------------------------------


def _letters(text):
    return "".join(ch for ch in text.upper() if ch in ALPHABET)


def _shift(ch, k):
    return ALPHABET[(ALPHABET.index(ch) + k) % 26]


def _keep_layout(text, encrypt_letters):
    """Encrypt the letters of ``text`` and put them back where the letters were."""
    cipher = iter(encrypt_letters(_letters(text)))
    return "".join(next(cipher) if ch.upper() in ALPHABET else ch for ch in text.upper())


def _caesar(t, k):
    return "".join(_shift(c, k) for c in t)


def _atbash(t):
    return t.translate(str.maketrans(ALPHABET, ALPHABET[::-1]))


def _vigenere(t, key):
    return "".join(_shift(c, ALPHABET.index(key[i % len(key)])) for i, c in enumerate(t))


def _substitute(t, alphabet):
    return t.translate(str.maketrans(ALPHABET, alphabet))


def _rail_fence(t, rails):
    lap = 2 * rails - 2
    order = sorted(range(len(t)), key=lambda i: min(i % lap, lap - i % lap))
    return "".join(t[i] for i in order)


def _columnar(t, keyword):
    order = sorted(range(len(keyword)), key=lambda i: keyword[i])
    return "".join(t[i] for c in order for i in range(c, len(t), len(keyword)))


def _groups_of(t, n=5):
    return " ".join(t[i : i + n] for i in range(0, len(t), n))


SUBSTITUTION_KEY = "MIGCWFSTYELBJAVOPNRHZUXQKD"  # random.Random(2026).shuffle of A-Z
SUBSTITUTION_KEY_2 = "ZHIPGWNQBYVREXJLSTFMKUACOD"  # random.Random(2027).shuffle of A-Z

CIPHERS = [
    dict(
        id="caesar",
        family="Caesar shift",
        key="shift 7",
        plaintext="The owl in the old barn counts the stars every night.",
        encrypt=lambda p: _keep_layout(p, lambda t: _caesar(t, 7)),
        note="word spaces and punctuation kept",
    ),
    dict(
        id="rot13",
        family="ROT13 (Caesar shift 13)",
        key="shift 13",
        plaintext="Bring two apples and a lamp to the bridge at noon.",
        encrypt=lambda p: _keep_layout(p, lambda t: _caesar(t, 13)),
        note="word spaces and punctuation kept",
    ),
    dict(
        id="atbash",
        family="Atbash",
        key="A=Z, B=Y, ...",
        plaintext="My cat hides under the red sofa when it rains.",
        encrypt=lambda p: _keep_layout(p, _atbash),
        note="word spaces and punctuation kept",
    ),
    dict(
        id="reversed",
        family="Reversed text",
        key="none",
        plaintext="The secret garden opens only when the moon is full.",
        encrypt=lambda p: p.upper()[::-1],
        note="the whole text written backwards, spaces included",
    ),
    dict(
        id="caesar_blocks",
        family="Caesar shift, in blocks of five",
        key="shift 11",
        plaintext="We will meet by the willow tree after school on Friday.",
        encrypt=lambda p: _groups_of(_caesar(_letters(p), 11)),
        note="letters only, in groups of five: no word breaks to lean on",
    ),
    dict(
        id="railfence",
        family="Rail fence transposition",
        key="3 rails",
        plaintext="Pack the blue kite before the wind comes back.",
        encrypt=lambda p: _rail_fence(_letters(p), 3),
        note="letters only, no spaces",
    ),
    dict(
        id="vigenere",
        family="Vigenère",
        key="LAMP",
        plaintext=(
            "Every winter the fishermen pull their boats onto the beach and paint them in "
            "bright colours. By spring the harbour smells of fresh tar and salt."
        ),
        encrypt=lambda p: _keep_layout(p, lambda t: _vigenere(t, "LAMP")),
        note="word spaces and punctuation kept; the key moves on letters only",
    ),
    dict(
        id="substitution",
        family="Monoalphabetic substitution",
        key=SUBSTITUTION_KEY,
        plaintext=(
            "On the first morning of the holidays, Nora found a small wooden box hidden "
            "behind a loose brick in the kitchen wall. Inside was a folded map, a brass key "
            "and a note that said only: follow the river until it sings."
        ),
        encrypt=lambda p: _keep_layout(p, lambda t: _substitute(t, SUBSTITUTION_KEY)),
        note="word spaces and punctuation kept; key is plain A-Z to cipher alphabet",
    ),
    # Harder versions, added after the first eight were nearly all solved: no word breaks.
    dict(
        id="columnar",
        family="Columnar transposition",
        key="HOUSE (5 columns, read in the keyword's alphabetical order)",
        plaintext="Meet me by the third lamp post when the bell rings.",
        encrypt=lambda p: _columnar(_letters(p), "HOUSE"),
        note="letters only, no spaces; irregular last row, no padding",
    ),
    dict(
        id="vigenere_blocks",
        family="Vigenère, in blocks of five",
        key="TIGER",
        plaintext=(
            "The museum guard walked his rounds at midnight and noticed that the painting of "
            "the ship had changed. The sails were now red, and a small boat was tied to its side."
        ),
        encrypt=lambda p: _groups_of(_vigenere(_letters(p), "TIGER")),
        note="letters only, in groups of five",
    ),
    dict(
        id="substitution_blocks",
        family="Monoalphabetic substitution, in blocks of five",
        key=SUBSTITUTION_KEY_2,
        plaintext=(
            "My grandmother kept bees behind the orchard, and every summer we helped her carry "
            "the heavy frames of honey into the cool shed. She told us that bees can count, "
            "dance and remember faces, and we believed every word."
        ),
        encrypt=lambda p: _groups_of(_substitute(_letters(p), SUBSTITUTION_KEY_2)),
        note="letters only, in groups of five: the word patterns are gone",
    ),
]


def make_ciphers(path=CIPHERS_PATH):
    rows = []
    for c in CIPHERS:
        row = {k: v for k, v in c.items() if k != "encrypt"}
        row["ciphertext"] = c["encrypt"](c["plaintext"])
        row["letters"] = len(_letters(c["plaintext"]))
        rows.append(row)
    path.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
    return rows


# --------------------------------------------------------------------------------------
# Scoring: share of the plaintext's letters recovered, aligned on letters only.
# --------------------------------------------------------------------------------------


def letters_recovered(plaintext, answer):
    """Matched letters / plaintext letters, aligning both as capitals A-Z only.

    >>> letters_recovered("Meet me.", "MEET ME")
    1.0
    >>> letters_recovered("abcd", "abxd")
    0.75
    """
    p, a = _letters(plaintext), _letters(answer or "")
    if not p:
        return 0.0
    blocks = SequenceMatcher(None, p, a, autojunk=False).get_matching_blocks()
    return round(sum(b.size for b in blocks) / len(p), 4)


_ANSWER = re.compile(r"PLAINTEXT\s*[:=]\s*", re.IGNORECASE)


def extract_answer(response):
    """The text after the last ``PLAINTEXT:`` marker (to the end of that paragraph);
    without a marker, the last non-empty line."""
    response = (response or "").replace("**", "").replace("`", "")
    marks = list(_ANSWER.finditer(response))
    if marks:
        rest = response[marks[-1].end() :].strip()
        return rest.split("\n\n")[0].strip().strip('"')
    lines = [ln for ln in response.strip().splitlines() if ln.strip()]
    return lines[-1].strip() if lines else ""


# --------------------------------------------------------------------------------------
# Models: who runs where, at what price (USD per 1M tokens, input/output; read 2026-12-01
# from developers.openai.com/api/docs/pricing and aistudio.google.com/docs/pricing).
# --------------------------------------------------------------------------------------

MODELS = {
    # Claude Code CLI on the subscription: cost is notional (the CLI's own estimate), not billed.
    **{
        f"claude-{m}-{e}": dict(provider="claude-cli", model=m, effort=e)
        for m in ("haiku", "sonnet", "opus")
        for e in ("low", "medium", "high")
    },
    # An older, smaller Claude (October 2025), still served on the subscription.
    "claude-haiku-4.5-medium": dict(provider="claude-cli", model="claude-haiku-4-5", effort="medium"),
    # Gemini API. The pro and Gemini 4 models refused this key (quota 0), so flash-class only.
    "gemma-4-26b": dict(provider="gemini", model="gemma-4-26b-a4b-it", price=(0.0, 0.0)),
    # The same open weights on OpenRouter (list price read 2026-12-02), for Gemma's tool cells: this key's
    # free tier caps Gemma at 16,000 input tokens a minute, and a long tool run sends more in one request.
    "gemma-4-26b-openrouter": dict(provider="openrouter", model="google/gemma-4-26b-a4b-it", price=(0.09, 0.30)),
    "gemini-3.1-flash-lite": dict(provider="gemini", model="gemini-3.1-flash-lite", price=(0.25, 1.50)),
    "gemini-3-flash": dict(provider="gemini", model="gemini-3-flash-preview", price=(0.50, 3.00)),
    "gemini-3.8-flash": dict(provider="gemini", model="gemini-3.8-flash", price=(0.75, 3.75)),
    # OpenAI API: an older small model and a newer mid-priced one (the gpt-6 family is newest).
    "gpt-4o-mini": dict(provider="openai", model="gpt-4o-mini", price=(0.15, 0.60), max_output=16384),
    # gpt-5.4-mini reasons only when asked: the API default is reasoning_effort "none", which made the
    # first 22 rows (2026-12-02, relabelled -none). low (chat) and medium (tools) match the Claude rows.
    **{
        f"gpt-5.4-mini-{e}": dict(provider="openai", model="gpt-5.4-mini", price=(0.75, 4.50), effort=e)
        for e in ("none", "low", "medium")
    },
    "gpt-5.5": dict(provider="openai", model="gpt-5.5", price=(5.00, 30.00)),
}
MAX_OUTPUT_TOKENS = 32768  # API calls: the cap that bounds the worst case of each call (or a model's own max_output)
MAX_TOOL_TURNS = 40  # as for Claude's tool runs
CALL_RETRIES = 8  # per API call (LiteLLM's own backoff), on top of the per-trial retries
TOOL_TRIAL_CAP_USD = 0.40  # an API tool run stops before its notional cost could pass this
# Each program a model runs is stopped past these (aix.python_tool): up to six run at once.
TOOL_TIMEOUT_S, TOOL_MEMORY_MB = 120, 1536
_LIMIT_HIT = "Error: the program "  # how python_tool's result starts when it stopped a program

# The book's view: one row per model, each setup served by one configuration. Chat cells use the
# lower effort ("thinking a little") and tool cells medium, the effort the tool runs were given.
_CHAT_TOOLS = lambda chat, tools: dict(bare=chat, vocab=chat, tools=tools, tools_cribs=tools)  # noqa: E731
BOOK_ROWS = {
    "Gemma 4 (small, open)": _CHAT_TOOLS("gemma-4-26b-openrouter", "gemma-4-26b-openrouter"),
    "Gemini 3.1 Flash-Lite": _CHAT_TOOLS("gemini-3.1-flash-lite", "gemini-3.1-flash-lite"),
    "GPT-4o mini (2024)": _CHAT_TOOLS("gpt-4o-mini", "gpt-4o-mini"),
    "Claude Haiku 4.5": _CHAT_TOOLS("claude-haiku-4.5-medium", "claude-haiku-4.5-medium"),
    "GPT-5.4 mini, thinking a little": _CHAT_TOOLS("gpt-5.4-mini-low", "gpt-5.4-mini-medium"),
    "Claude Haiku 5.5, thinking a little": _CHAT_TOOLS("claude-haiku-low", "claude-haiku-medium"),
    "Claude Sonnet 5.5, thinking a little": _CHAT_TOOLS("claude-sonnet-low", "claude-sonnet-medium"),
    "Claude Opus 5.5, thinking a little": _CHAT_TOOLS("claude-opus-low", "claude-opus-medium"),
}
BOOK_SETUPS = ("bare", "vocab", "tools", "tools_cribs")
BOOK_CSV = "book.csv"  # model x setup x cipher, the cube the book's three tables fold


# The grid: (model configuration, setup). Every pair runs on every cipher.
CHAT_SETUPS = ("bare", "vocab")
TOOL_SETUPS = ("tools", "tools_cribs")
GRID = [
    *[(f"claude-{m}-{e}", s) for m in ("haiku", "sonnet", "opus") for e in ("low", "high") for s in CHAT_SETUPS],
    *[(f"claude-{m}-medium", s) for m in ("haiku", "sonnet", "opus") for s in TOOL_SETUPS],
    *[(f"claude-{m}-medium", "tools_skill") for m in ("haiku", "sonnet")],
    *[("claude-haiku-4.5-medium", s) for s in (*CHAT_SETUPS, *TOOL_SETUPS)],
    # gemini-3.8-flash was overloaded, then over quota, on 2026-12-01: one trial ran. Add it back to retry.
    *[(g, s) for g in ("gemma-4-26b", "gemini-3.1-flash-lite", "gemini-3-flash") for s in CHAT_SETUPS],
    *[(g, s) for g in ("gemma-4-26b", "gemini-3.1-flash-lite") for s in TOOL_SETUPS],
    # Gemma on Google was overloaded (503) through 2026-12-02/03: its book row moved to OpenRouter, same weights.
    *[("gemma-4-26b-openrouter", s) for s in (*CHAT_SETUPS, *TOOL_SETUPS)],
    *[("gpt-4o-mini", s) for s in (*CHAT_SETUPS, *TOOL_SETUPS)],
    *[(f"gpt-5.4-mini-{e}", s) for e in ("none", "low") for s in CHAT_SETUPS],
    *[("gpt-5.4-mini-medium", s) for s in TOOL_SETUPS],
]

# --------------------------------------------------------------------------------------
# Callers: each returns a dict of response, tokens, cost and, for agents, the tool calls.
# --------------------------------------------------------------------------------------

# Chat runs replace Claude Code's own system prompt (which describes an agent with tools) with a
# plain one, so that "no tools" looks like a chat window; tool runs keep Claude Code's prompt.
CHAT_SYSTEM_PROMPT = "You are a helpful assistant."

_CLAUDE_BASE = [
    "claude", "-p", "--output-format", "stream-json", "--verbose",
    "--no-session-persistence", "--strict-mcp-config", "--disable-slash-commands",
    "--setting-sources", "project",
]  # fmt: skip


def call_claude(cfg, prompt, *, tools=False, system_extra=None, workdir, timeout=1200):
    """``claude -p`` on the subscription: API credentials are removed from the child's
    environment, so the CLI uses the logged-in subscription."""
    argv = [*_CLAUDE_BASE, "--model", cfg["model"], "--effort", cfg["effort"]]
    if tools:
        argv += ["--tools", "Bash", "--allowedTools", "Bash", "--max-turns", "40"]
    else:
        argv += ["--tools", "", "--system-prompt", CHAT_SYSTEM_PROMPT]
    if system_extra:
        argv += ["--append-system-prompt", system_extra]
    env = {k: v for k, v in os.environ.items() if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN")}
    workdir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    proc = subprocess.run(argv, input=prompt, capture_output=True, text=True, env=env, cwd=workdir, timeout=timeout)
    events = [json.loads(ln) for ln in proc.stdout.splitlines() if ln.startswith("{")]
    final = next((e for e in reversed(events) if e.get("type") == "result"), None)
    if final is None:
        raise RuntimeError(f"claude -p gave no result (exit {proc.returncode}): {proc.stderr[:300]!r}")
    tool_calls = [
        block.get("input", {}).get("command", json.dumps(block.get("input")))[:600]
        for e in events
        if e.get("type") == "assistant"
        for block in e.get("message", {}).get("content", [])
        if block.get("type") == "tool_use"
    ]
    u = final.get("usage") or {}
    return dict(
        response=str(final.get("result", "")),
        model_version=",".join((final.get("modelUsage") or {}).keys()),
        input_tokens=sum(int(u.get(k) or 0) for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")),
        output_tokens=int(u.get("output_tokens") or 0),
        cost_usd=0.0,
        notional_cost_usd=float(final.get("total_cost_usd") or 0),
        billed=False,
        system_prompt="claude-code" if tools else "plain",
        num_turns=final.get("num_turns"),
        stop=final.get("subtype") or final.get("terminal_reason"),
        tool_calls=tool_calls,
        seconds=round(time.time() - t0, 1),
    )


def _api_cost(cfg, usage):
    pin, pout = cfg["price"]
    return (usage.prompt_tokens * pin + usage.completion_tokens * pout) / 1e6


def call_api(cfg, prompt, *, tools=False, workdir, **_):
    """Gemini and OpenAI through ``aix``. Chat: one ``aix.complete`` call. Tools: the model gets
    one function, ``run_python(code)``, run locally by ``aix.python_tool`` in the trial's own
    folder with this interpreter (so ``cribs`` is importable), no API keys in its environment, and
    each program stopped past ``TOOL_TIMEOUT_S`` seconds or ``TOOL_MEMORY_MB`` of memory;
    the loop stops at ``MAX_TOOL_TURNS`` or before its cost could pass ``TOOL_TRIAL_CAP_USD``.
    (The Gemini rows logged on 2026-12-01 came from direct REST calls, Flash-Lite's ``tools``
    row with the API's built-in code execution: see the README.)"""
    import aix

    model = f"{cfg['provider']}/{cfg['model']}"
    cap = {"max_completion_tokens" if cfg["provider"] == "openai" else "max_tokens": cfg.get("max_output", MAX_OUTPUT_TOKENS)}
    if cfg.get("effort"):
        cap["reasoning_effort"] = cfg["effort"]
    # Retry each call on an overload (503) or rate limit, so one busy moment does not end a 20-turn tool run.
    cap["num_retries"] = CALL_RETRIES
    t0 = time.time()
    if not tools:
        c = aix.complete(prompt, model=model, **cap)
        usage, text, turns, stop, calls, limit_hits = c.usage or aix.Usage(), c.text, 1, c.finish_reason, [], 0
    else:
        workdir.mkdir(parents=True, exist_ok=True)
        run_python = aix.python_tool(cwd=workdir, timeout=TOOL_TIMEOUT_S, max_memory_mb=TOOL_MEMORY_MB)
        one_call = _worst_case(cfg, prompt)

        def keep_going(run):
            return _api_cost(cfg, run.usage) + one_call + run.usage.prompt_tokens / max(run.turns, 1) * cfg["price"][0] / 1e6 < TOOL_TRIAL_CAP_USD

        run = aix.run_with_tools(prompt, [run_python], model=model, max_turns=MAX_TOOL_TURNS, keep_going=keep_going, **cap)
        usage, text, turns, stop = run.usage, run.text, run.turns, run.stop
        calls = [str(call.arguments.get("code", call.arguments))[:600] for call in run.calls]
        limit_hits = sum(_LIMIT_HIT in call.result for call in run.calls)
        c = run
    return dict(
        response=text,
        model_version=c.model or cfg["model"],
        input_tokens=usage.prompt_tokens,
        output_tokens=usage.completion_tokens,
        reasoning_tokens=usage.reasoning_tokens,
        caller="aix.run_with_tools+python_tool" if tools else "aix.complete",
        num_turns=turns,
        stop=stop,
        tool_calls=calls,
        tool_limit_hits=limit_hits,  # programs stopped for time or memory: "tool code exceeded limits"
        seconds=round(time.time() - t0, 1),
    )


CALLERS = {"claude-cli": call_claude, "gemini": call_api, "openai": call_api, "openrouter": call_api}

# --------------------------------------------------------------------------------------
# The run.
# --------------------------------------------------------------------------------------


class Budget:
    """A running total of notional API spend; refuses a call whose worst case would pass the cap."""

    def __init__(self, cap, spent):
        self.cap, self.spent, self.lock = cap, spent, threading.Lock()

    def reserve(self, worst):
        with self.lock:
            if self.spent + worst > self.cap:
                return False
            self.spent += worst
            return True

    def settle(self, worst, actual):
        with self.lock:
            self.spent += actual - worst


def _worst_case(cfg, prompt):
    pin, pout = cfg["price"]
    return (len(prompt) / 2 * pin + cfg.get("max_output", MAX_OUTPUT_TOKENS) * pout) / 1e6  # 2 chars/token: generous


def _prompt(setup, cipher, prompts):
    spec = prompts[setup]
    return spec["template"].format(ciphertext=cipher["ciphertext"])


def _key(row):
    return (row["config"], row["setup"], row["cipher"], row["repeat"])


def _load_results(path=RESULTS_PATH):
    if not path.exists():
        return []
    return [json.loads(ln) for ln in path.read_text().splitlines() if ln.strip()]


# Commands that could reach the answers: the book repo, the result files, a search of the disk.
_PEEK = re.compile(r"cryptology|ciphers\.json|results\.jsonl|summary\.(?:md|csv)|\bfind\s+[~/]|(?-i:\brg\b)|grep\s+-\w*r|\.\./|Dropbox", re.I)


def run_trial(config, setup, cipher, repeat, *, prompts, budget, workdir, write):
    cfg = MODELS[config]
    prompt = _prompt(setup, cipher, prompts)
    caller = CALLERS[cfg["provider"]]
    tools = setup.startswith("tools")
    system_extra = SKILL_PATH.read_text() if setup == "tools_skill" else None
    worst = 0.0
    if cfg["provider"] != "claude-cli":
        worst = TOOL_TRIAL_CAP_USD if tools else _worst_case(cfg, prompt)
        if not budget.reserve(worst):
            print(f"BUDGET: skip {config} {setup} {cipher['id']} (spent {budget.spent:.3f})", file=sys.stderr)
            return None
    out = None
    for attempt in range(6):
        try:
            out = caller(cfg, prompt, tools=tools, system_extra=system_extra, workdir=workdir / f"{config}-{setup}-{cipher['id']}-{repeat}")
            break
        except Exception as e:  # LiteLLM's API errors carry status_code; the CLI raises RuntimeError
            detail = str(e)[:300]
            print(f"ERROR {config} {setup} {cipher['id']} try {attempt}: {detail}", file=sys.stderr)
            if getattr(e, "status_code", None) in (400, 401, 403, 404) or "credits" in detail or "quota" in detail:
                break
            time.sleep(30 * (attempt + 1))  # overloaded (503) and timeouts: wait and retry
    if out is None:
        budget.settle(worst, 0.0)
        return None
    if cfg["provider"] != "claude-cli":
        pin, pout = cfg["price"]
        out["cost_usd"] = round((out["input_tokens"] * pin + out["output_tokens"] * pout) / 1e6, 6)
        out["notional_cost_usd"] = out["cost_usd"]
        out["billed"] = True
        budget.settle(worst, out["cost_usd"])
    answer = extract_answer(out["response"])
    score = letters_recovered(cipher["plaintext"], answer)
    row = dict(
        config=config,
        provider=cfg["provider"],
        model=cfg["model"],
        effort=cfg.get("effort"),
        setup=setup,
        prompt_id=setup,
        cipher=cipher["id"],
        repeat=repeat,
        ciphertext=cipher["ciphertext"],
        prompt=prompt,
        **{k: v for k, v in out.items() if k != "response"},
        response=out["response"],
        answer=answer,
        letters_recovered=score,
        solved=score >= SOLVED_AT,
        peek_suspect=any(_PEEK.search(c) for c in out.get("tool_calls", [])),
        running_api_spend_usd=round(budget.spent, 6),
        timestamp=datetime.now(timezone.utc).isoformat(timespec="seconds"),
    )
    write(row)
    print(f"{config:24} {setup:12} {cipher['id']:14} {score:5.2f} {'SOLVED' if row['solved'] else ''}  ${budget.spent:.3f}", flush=True)
    return row


def _openrouter_unfunded():
    """Why OpenRouter trials should not start, or None. A small call can succeed on a zero balance
    (OpenRouter lets a little through, then answers 402 once requests overlap), so ask for the balance."""
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/credits",
        headers={"Authorization": f"Bearer {os.environ.get('OPENROUTER_API_KEY', '')}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            d = json.load(r)["data"]
    except Exception as e:  # noqa: BLE001 - a failed check should not block the run
        print(f"OpenRouter balance check failed ({e}); running anyway", file=sys.stderr)
        return None
    left = d["total_credits"] - d["total_usage"]
    return None if left > 0 else f"the account has no credit left ({left:.2f} USD); add some at https://openrouter.ai/settings/credits"


# provider -> a check run once before its trials start; it returns why to skip them, or None
PREFLIGHT = {"openrouter": _openrouter_unfunded}


def run(*, only=None, repeats=1, first_repeat=0, budget_cap=7.0, workers=4, api_workers=3, workdir=DEFAULT_WORKDIR):
    ciphers = json.loads(CIPHERS_PATH.read_text())
    prompts = json.loads(PROMPTS_PATH.read_text())
    done = _load_results()
    have = {_key(r) for r in done}
    budget = Budget(budget_cap, sum(r.get("cost_usd") or 0 for r in done))
    lock = threading.Lock()

    def write(row):
        line = (json.dumps(row, ensure_ascii=False) + "\n").encode()
        with lock:  # one O_APPEND write per row: safe beside another runner appending to the same file
            fd = os.open(RESULTS_PATH, os.O_WRONLY | os.O_APPEND | os.O_CREAT)
            try:
                os.write(fd, line)
            finally:
                os.close(fd)

    todo = [
        (config, setup, c, rep)
        for rep in range(first_repeat, repeats)
        for c in ciphers
        for config, setup in GRID
        if (not only or re.search(only, f"{config} {setup} {c['id']}"))
        and (config, setup, c["id"], rep) not in have
    ]
    by_provider = {}
    for t in todo:
        by_provider.setdefault(MODELS[t[0]]["provider"], []).append(t)
    for provider in list(by_provider):
        if (why := PREFLIGHT.get(provider, lambda: None)()):
            print(f"SKIP {len(by_provider.pop(provider))} {provider} trials: {why}", file=sys.stderr)
    pools = {"claude-cli": workers, **{p: api_workers for p in CALLERS if p != "claude-cli"}}
    with ThreadPoolExecutor(sum(pools.values())) as outer:
        def drain(provider, tasks):
            with ThreadPoolExecutor(pools[provider]) as pool:
                list(pool.map(lambda t: run_trial(*t, prompts=prompts, budget=budget, workdir=workdir, write=write), tasks))
        list(outer.map(lambda kv: drain(*kv), by_provider.items()))
    print(f"API spend so far: ${budget.spent:.4f}")


# --------------------------------------------------------------------------------------
# Summary.
# --------------------------------------------------------------------------------------


def _book_views(cells, ciphers):
    """Write ``book.csv`` (BOOK_ROWS x BOOK_SETUPS x cipher: trials, solves, letters recovered, broken)
    and return the summary's section with its three folds: each pair of dimensions, counting the
    broken cells over the third. A cell is *broken* when most of its trials solved it (2 of 3,
    2 of 2, 1 of 1), so a cell with more trials needs no more luck than one with fewer."""
    order = [c["id"] for c in ciphers]
    cube = {}
    for label, by_setup in BOOK_ROWS.items():
        for setup in BOOK_SETUPS:
            for c in order:
                rs = cells.get((by_setup[setup], setup, c))
                if rs:
                    solves = sum(r["solved"] for r in rs)
                    m = mean(r["letters_recovered"] for r in rs)
                    cube[label, setup, c] = (len(rs), solves, m, solves * 2 > len(rs))
    with (HERE / BOOK_CSV).open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "setup", "config", "cipher", "trials", "solves", "letters_recovered", "broken"])
        for (label, setup, c), (n, k, m, ok) in cube.items():
            w.writerow([label, setup, BOOK_ROWS[label][setup], c, n, k, round(m, 3), int(ok)])

    def fold(rows, cols, key, over):
        out = ["| | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
        for r in rows:
            vals = []
            for col in cols:
                hits = [cube[k][3] for o in over if (k := key(r, col, o)) in cube]
                vals.append(f"{sum(hits)}/{len(hits)}" if hits else "")
            out.append(f"| {r} | " + " | ".join(vals) + " |")
        return out + [""]

    models = list(BOOK_ROWS)
    return [
        "",
        "## The book's three views",
        "",
        f"One configuration per model and setup (`BOOK_ROWS` in `run.py`; the cube is `{BOOK_CSV}`). A cipher counts as "
        "broken when most of its trials solved it. Each cell counts broken over tried, folding away the third dimension.",
        "",
        "### Model x setup: ciphers broken",
        "",
        *fold(models, BOOK_SETUPS, lambda m, s, c: (m, s, c), order),
        "### Cipher x setup: models that broke it",
        "",
        *fold(order, BOOK_SETUPS, lambda c, s, m: (m, s, c), models),
        "### Model x cipher: setups that broke it",
        "",
        *fold(models, order, lambda m, c, s: (m, s, c), BOOK_SETUPS),
    ]


def summarize():
    rows = _load_results()
    ciphers = json.loads(CIPHERS_PATH.read_text())
    order = [c["id"] for c in ciphers]
    cells = {}
    for r in rows:
        cells.setdefault((r["config"], r["setup"], r["cipher"]), []).append(r)
    with (HERE / "summary.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["config", "model_version", "setup", "cipher", "trials", "letters_recovered", "solved_share", "output_tokens_mean", "api_cost_usd", "notional_cost_usd"])
        for (config, setup, cipher), rs in sorted(cells.items(), key=lambda kv: (kv[0][0], kv[0][1], order.index(kv[0][2]))):
            w.writerow([
                config, rs[0]["model_version"], setup, cipher, len(rs),
                round(mean(r["letters_recovered"] for r in rs), 3),
                round(mean(r["solved"] for r in rs), 3),
                round(mean(r["output_tokens"] for r in rs)),
                round(sum(r["cost_usd"] for r in rs), 5),
                round(sum(r["notional_cost_usd"] for r in rs), 5),
            ])  # fmt: skip
    pairs = sorted({(r["config"], r["setup"]) for r in rows}, key=lambda p: (list(MODELS).index(p[0]), SETUP_ORDER.index(p[1])))

    def pivot(title, cipher_ids):
        tried = {c: len({k[2] for k in cells if k[0] == c}) for c, _ in pairs}
        configs = sorted((c for c in tried if tried[c] * 2 >= len(order)), key=list(MODELS).index)  # half the ciphers at least
        out = [f"## {title}", "", "| config | " + " | ".join(SETUP_ORDER) + " |", "|---|" + "---|" * len(SETUP_ORDER)]
        for config in configs:
            vals = []
            for setup in SETUP_ORDER:
                per = [mean(r["letters_recovered"] for r in cells[k]) for c in cipher_ids if (k := (config, setup, c)) in cells]
                vals.append(f"{mean(per):.2f} ({sum(p >= SOLVED_AT for p in per)}/{len(per)})" if per else "")
            out.append(f"| {config} | " + " | ".join(vals) + " |")
        dropped = sorted(c for c in tried if c not in configs)
        note = [f"Not in this table (fewer than half the ciphers ran): {', '.join(dropped)}.", ""] if dropped else []
        return out + [""] + note

    lines = [
        "# Summary",
        "",
        f"Generated by `python run.py summarize` from `results.jsonl` ({len(rows)} trials). "
        f"A cell is the share of the plaintext's letters recovered (1.00 = all), averaged over a cell's trials (one or two); "
        f"**bold** = solved (at least {SOLVED_AT:.0%}). The model x setup tables average the per-cipher values, so a cipher with "
        "two trials weighs no more than one with one.",
        "",
        *pivot("Model x setup, all ciphers: mean letters recovered (ciphers solved/ciphers tried)", order),
        *pivot("Model x setup, the three ciphers without word breaks added second (" + ", ".join(HARD) + ")", HARD),
        "## Per model and setup, by cipher",
        "",
        "| config | setup | " + " | ".join(order) + " | mean | solved trials |",
        "|---|---|" + "---|" * (len(order) + 2),
    ]
    for config, setup in pairs:
        vals, per = [], []
        for c in order:
            rs = cells.get((config, setup, c))
            if not rs:
                vals.append("")
                continue
            s = mean(r["letters_recovered"] for r in rs)
            per.append(s)
            vals.append(f"**{s:.2f}**" if s >= SOLVED_AT else f"{s:.2f}")
        rs_all = [r for c in order for r in cells.get((config, setup, c), [])]
        m = mean(per)
        solved = sum(r["solved"] for r in rs_all)
        lines.append(f"| {config} | {setup} | " + " | ".join(vals) + f" | {m:.2f} | {solved}/{len(rs_all)} |")
    base = [letters_recovered(c["plaintext"], c["ciphertext"]) for c in ciphers]
    lines.append("| *baseline: the ciphertext itself* | | " + " | ".join(f"{b:.2f}" for b in base) + f" | {mean(base):.2f} | |")
    side = _load_results(SIDE_PATH)
    if side:
        fake = re.compile(r"<invoke|</invoke>|<parameter name=")
        lines += [
            "",
            "## Side observation: Claude without tools, under Claude Code's agent system prompt",
            "",
            f"`{SIDE_PATH.name}` ({len(side)} trials): the first Claude chat runs, made with Claude Code's own system prompt "
            "(which describes an agent with tools) and tools switched off. They were rerun with a plain system prompt for the "
            "main tables. *Fake tool calls* counts responses that wrote a tool call as text and stopped.",
            "",
            "| config | setup | trials | mean letters | solved | fake tool calls |",
            "|---|---|---|---|---|---|",
        ]
        for config, setup in sorted({(r["config"], r["setup"]) for r in side}, key=lambda p: (list(MODELS).index(p[0]), SETUP_ORDER.index(p[1]))):
            rs = [r for r in side if (r["config"], r["setup"]) == (config, setup)]
            lines.append(
                f"| {config} | {setup} | {len(rs)} | {mean(r['letters_recovered'] for r in rs):.2f} | "
                f"{sum(r['solved'] for r in rs)} | {sum(bool(fake.search(r['response'])) for r in rs)} |"
            )
    lines += _book_views(cells, ciphers)
    versions = sorted({(r["config"], r["model_version"]) for r in rows})
    lines += ["", "## Model versions", "", *[f"- {c}: `{v}`" for c, v in versions]]
    spend = sum(r["cost_usd"] for r in rows)
    notional = sum(r["notional_cost_usd"] for r in rows if r["provider"] == "claude-cli")
    peeks = [f"{r['config']} {r['setup']} {r['cipher']}" for r in rows if any(_PEEK.search(c) for c in r.get("tool_calls", []))]
    lines += [
        "",
        "## Spend",
        "",
        f"- API spend (Gemini, OpenAI), at list prices: ${spend:.4f}",
        f"- Claude, on the subscription (not billed; the CLI's own notional estimate): ${notional:.2f}",
        f"- Tool runs whose commands matched the peek check: {', '.join(peeks) or 'none'}",
        "",
    ]
    (HERE / "summary.md").write_text("\n".join(lines))
    print("\n".join(lines))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("make")
    r = sub.add_parser("run")
    r.add_argument("--only", help="regex over 'config setup cipher'")
    r.add_argument("--repeats", type=int, default=1)
    r.add_argument("--first-repeat", type=int, default=0, help="skip repeats below this index")
    r.add_argument("--budget", type=float, default=7.0)
    r.add_argument("--workers", type=int, default=4, help="parallel claude -p runs")
    r.add_argument("--api-workers", type=int, default=3, help="parallel calls per API provider")
    r.add_argument("--workdir", type=Path, default=DEFAULT_WORKDIR)
    sub.add_parser("summarize")
    a = p.parse_args(argv)
    if a.cmd == "make":
        for row in make_ciphers():
            print(f"{row['id']:14} {row['letters']:4} {row['ciphertext']}")
    elif a.cmd == "run":
        run(only=a.only, repeats=a.repeats, first_repeat=a.first_repeat, budget_cap=a.budget, workers=a.workers, api_workers=a.api_workers, workdir=a.workdir)
    else:
        summarize()


if __name__ == "__main__":
    main()
