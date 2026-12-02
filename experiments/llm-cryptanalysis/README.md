# How well do AI models break small classical ciphers?

A small, logged experiment for the book's chapter on AI-assisted cryptanalysis. Run on **2026-12-01**, extended on **2026-12-02** (OpenAI models, the missing tool cells, and three trials per cell for the book's eight models). Results change as models change: every trial records the exact model version that answered.

**The question.** If you paste a short ciphertext into an AI and ask it to decrypt it, how far does it get, and how much does that depend on (a) the model, (b) the words you use (naming the candidate ciphers and the methods), and (c) whether it can run code, with or without a codebreaking toolbox and a skill that says how to use it?

## Design

**Ciphers** (`ciphers.json`: plaintext, key, ciphertext, notes). Eleven short texts of our own, one to three sentences, never competition text, from easy to hard. The first eight were the plan; when nearly every Claude model solved all eight, three harder ones without word breaks were added the same day (the last three rows):

| id | cipher | letters | layout |
|---|---|---|---|
| caesar | Caesar, shift 7 | 42 | word spaces and punctuation kept |
| rot13 | ROT13 | 39 | word spaces kept |
| atbash | Atbash | 36 | word spaces kept |
| reversed | the text written backwards | 41 | spaces kept, reversed too |
| caesar_blocks | Caesar, shift 11 | 44 | letters only, in groups of five |
| railfence | rail fence, 3 rails | 37 | letters only |
| vigenere | Vigenère, key LAMP | 117 | word spaces kept, key moves on letters only |
| substitution | monoalphabetic substitution, random key | 167 | word spaces and punctuation kept |
| columnar | columnar transposition, keyword HOUSE | 40 | letters only |
| vigenere_blocks | Vigenère, key TIGER | 130 | letters only, in groups of five |
| substitution_blocks | monoalphabetic substitution, another random key | 171 | letters only, in groups of five |

The Vigenère and substitution texts are longer because their attacks need letters to count. Keeping word spaces makes a substitution far easier (word shapes such as THE and a one-letter A show through), so each of the hard ciphers comes twice: with word breaks, and in the grouped form competitions use. `caesar_blocks` does the same for an easy cipher.

**Setups** (`prompts.json` holds the exact templates):

1. `bare`: "Decrypt this:" and the ciphertext.
2. `vocab`: the same plus a short paragraph naming the families to consider (Caesar and ROT13, Atbash, reversed text, substitution, Vigenère, rail fence and columnar) and the methods (frequency analysis, try all 26 shifts, index of coincidence, key length by Kasiski or IoC, column-by-column frequency, anagramming by rails and widths).
3. `tools`: the bare request, and the model can run code. For Claude: `claude -p` with the Bash tool allowed (Python 3 available), up to 40 turns. For Gemini and OpenAI models: one function, `run_python(code)`, which the runner executes locally (`aix.run_with_tools` with `aix.python_tool`: a subprocess in the trial's own empty folder, no API keys in its environment), up to 40 turns and at most 0.40 USD per trial. Each program stops past 120 seconds or 1,536 MB of memory, with everything it started (a model once wrote a program that tried to list every ordering of the alphabet); rows log `tool_limit_hits`, the programs stopped that way. The one exception is the first trial of Gemini 3.1 Flash-Lite's `tools` cells, run on 2026-12-01 with the Gemini API's built-in code execution tool instead (a sandbox at Google, where `cribs` cannot be installed).
4. `tools_cribs`: tools, plus one sentence: you may use the Python package [cribs](https://pypi.org/project/cribs/), the book's companion toolbox (installed).
5. `tools_skill`: as `tools_cribs`, with the cribs agent skill *codebreaker* (`codebreaker-skill.md`, copied from the cribs repository: measure, name the family, attack, check) appended to the system prompt. This is the far end of the spectrum: an agent given tools and a skill that says how to use them.

Every prompt ends with the same line, asking for a final line `PLAINTEXT: ...`, so that the answer can be scored without judgement. That line names no cipher and no method.

**Models.**

- Claude, through the Claude Code CLI (`claude -p`) on a subscription, with API keys removed from the child's environment (checked: `claude auth status` reports a claude.ai login), the user's settings, hooks, memory files and MCP servers not loaded (`--setting-sources project --strict-mcp-config`, run in an empty folder). Chat runs (`bare`, `vocab`) have tools switched off and Claude Code's own system prompt replaced by "You are a helpful assistant.", so that they look like a chat window; tool runs keep Claude Code's agent prompt, which is the agent. Models: Haiku 5.5, Sonnet 5.5 and Opus 5.5 at effort `low` and `high` for the chat setups (`bare`, `vocab`), at `medium` for the tool setups; and the older Haiku 4.5 (October 2025) at `medium` across `bare`, `vocab`, `tools`, `tools_cribs`. The aliases `haiku`, `sonnet`, `opus` resolved to `claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5` (each trial logs the id).
- Google, through the Gemini API: Gemma 4 26B (an open model, about 4B parameters active), Gemini 3.1 Flash-Lite and Gemini 3 Flash (preview), on `bare` and `vocab`; Gemma 4 and 3.1 Flash-Lite also on `tools` and `tools_cribs` (the last three of those four cells added on 2026-12-02). This key's free tier caps Gemma at 16,000 input tokens a minute, and a long tool run sends more than that in a single request, so Gemma's tool cells could not finish on Google; they ran on [OpenRouter](https://openrouter.ai/google/gemma-4-26b-a4b-it) instead (config `gemma-4-26b-openrouter`, the same open weights, 0.09 and 0.30 USD per million tokens). The few Gemma tool trials that did finish on Google are kept in the data but not in the book's tables. Gemini 3.8 Flash, the strongest Flash model, was planned but was overloaded and then over quota (one trial ran); the pro and Gemini 4 models answered "quota exceeded" for this key, and 2.5 Flash-Lite is closed to new users, so the oldest and the strongest Google models are missing.
- OpenAI: `gpt-4o-mini` (July 2024, small and older, beside Haiku 4.5 and Gemma) and `gpt-5.4-mini` (March 2026, newer but not the newest family, beside Haiku 5.5 and the Flash models), on all four setups. (`gpt-5.5` was planned first and dropped for cost: 5 and 30 USD per million tokens against 0.75 and 4.50.) Credits were added on 2026-12-02. **gpt-5.4-mini reasons only when asked:** the API's default `reasoning_effort` is `none`, which made its first 22 trials (kept as `gpt-5.4-mini-none`); the book's rows use `low` for chat and `medium` for tools, as for Claude. OpenAI refuses function tools together with a reasoning effort on its chat endpoint, so those tool runs go through its Responses endpoint (aix does this itself since [addaix/aix#115](https://github.com/addaix/aix/pull/115)).
- **How the calls are made.** Gemini and OpenAI calls go through [aix](https://github.com/addaix/aix), the fleet's facade over LiteLLM (`aix.complete` for chat, `aix.run_with_tools` for tool runs). The Gemini chat rows of 2026-12-01 were made earlier with direct REST calls to the same API, with the same prompt and output cap.

**Scoring.** The answer is the text after the last `PLAINTEXT:` marker. Both it and the plaintext are reduced to capitals A to Z and aligned (Python's `difflib.SequenceMatcher`); the score is the share of the plaintext's letters found in matching runs, in order. **Solved** means at least 90%. The baseline row (the ciphertext itself given as the answer) shows what the alignment gives for free: for transpositions, whose letters are the plaintext's own letters moved, it is not zero.

**Trials.** Three per cell (model x setup x cipher) for the book's eight models (`BOOK_ROWS` in `run.py`); one or two for the other configurations, and for some Google cells, where the free tier's quota ran out. A cipher counts as **broken** in a cell when most of its trials solved it (2 of 3, 2 of 2, 1 of 1). Enough to see the big contrasts; not enough to put a number on small ones.

## Budget

The owner's cap for paid APIs was 7 USD on 2026-12-01; on 2026-12-02 it allowed up to 3 USD more for OpenAI's first pass and 6 to 8 USD for the repeats. The estimate made before the grid, from list prices read on 2026-12-01 ([OpenAI](https://developers.openai.com/api/docs/pricing), [Gemini](https://aistudio.google.com/docs/pricing)) and about 400 input tokens and 1,000 to 15,000 output tokens per call (thinking included):

| rows | calls | estimate |
|---|---|---|
| Gemini (four models, two setups; two models with code execution) | 80 | about 1.0 USD |
| OpenAI (gpt-4o-mini about 0.01, gpt-5.5 about 3.8) | 32 | about 3.9 USD |
| Claude, on the subscription | about 200 | 0 USD billed |

The runner keeps a running total and refuses any call whose worst case (its prompt plus the 32,768-token output cap, at list price) would take the total past the cap. The grid later grew to eleven ciphers and a second trial on the harder ones; the guard applied throughout. Costs are computed at paid list prices even where the key may be on a free tier, so the logged spend is an upper bound. Claude's logged `notional_cost_usd` is the CLI's own estimate of what the run would have cost on the API; it was not billed.

**What was spent.** Billed, at list prices: Gemini 1.88 USD (2026-12-01 and -02; the key looks like a free-tier key, so the bill is probably lower), OpenAI 5.10 USD (2026-12-02: 1.40 for the first trial of each cell, 3.70 for the repeats), OpenRouter about 0.05 USD so far (Gemma's tool cells). Each trial logs `cost_usd`. Claude ran on the subscription (644 trials over the two days, plus 151 in the side observation below), which the CLI would have priced at about 63 USD on the API; it was not billed.

## Results

The book's eight models, one configuration each per setup (chat at the lower effort, tools at medium: `BOOK_ROWS` in `run.py`). Each cell is ciphers broken (solved in most trials) out of ciphers tried; the generated tables, including the two other folds of the same cube (cipher x setup, model x cipher), are at the end of [`summary.md`](summary.md), the cube itself in `book.csv`, and the book's heat maps are drawn from it by `guides/scripts/fig_ai_experiment.py`. Mean letters recovered for every configuration, cipher by cipher, are in `summary.md` too.

| model | bare | vocab | tools | tools + cribs |
|---|---|---|---|---|
| Gemma 4 26B (open, small) | 5/11 | 6/11 | 7/8 | 7/7 |
| Gemini 3.1 Flash-Lite | 2/11 | 4/11 | 8/11 | 9/11 |
| GPT-4o mini (July 2024) | 1/11 | 2/11 | 2/11 | 3/11 |
| Claude Haiku 4.5 (Oct 2025) | 7/11 | 6/11 | 8/11 | 10/11 |
| GPT-5.4 mini (low; tools medium) | 5/11 | 5/11 | 9/11 | 11/11 |
| Claude Haiku 5.5 (low; tools medium) | 7/11 | 8/11 | 10/11 | 11/11 |
| Claude Sonnet 5.5 (low; tools medium) | 10/11 | 11/11 | 11/11 | 11/11 |
| Claude Opus 5.5 (low; tools medium) | 10/11 | 11/11 | 11/11 | 11/11 |

At high effort, Sonnet 5.5 and Opus 5.5 solved all eleven bare, and Haiku 5.5 nine (one or two trials each; `summary.md`). Gemma's tool cells are incomplete (see Models); the table is regenerated with `python run.py summarize`.

**Easy ciphers are easy for everyone.** Caesar, ROT13, Atbash and reversed text were solved by nearly every model in every setup; the only slips were by the smallest (Gemini 3.1 Flash-Lite read "THE SUN IN THE SKY BURN COUNTS THE STARS" for "THE OWL IN THE OLD BARN COUNTS THE STARS"). The differences are all in the six harder ciphers, and most of all in the three without word breaks.

**Vocabulary turned failures into successes, and the effect repeated.** The same model, the same ciphertext, one paragraph naming the candidate ciphers and the methods:

- Sonnet 5.5 at low effort, columnar transposition: "not determined" in both bare trials (0.12), solved in both vocab trials.
- Opus 5.5 at low effort, Vigenère in blocks: "unsolved" in both bare trials (0.04), solved in both vocab trials.
- Haiku 5.5 at low effort: rail fence 0.27 to 1.00 and Caesar in blocks 0.59 to 1.00; overall 5 to 7 ciphers solved.
- Gemma 4 (one trial each): Vigenère and substitution 0.00 to 1.00. Gemini 3 Flash: Vigenère 0.27 to 1.00.

The words help a model that can carry out the method once it is named. They did not help the smallest model, which could not: Gemini 3.1 Flash-Lite went from 3 to 4 ciphers solved and its average did not move.

**Thinking longer is the other lever.** Haiku 5.5 went from 0.61 at low effort to 0.86 at high effort, bare; Sonnet and Opus at high effort solved everything without any hint.

**Tools made small models reliable, and the right toolbox made them complete.** Haiku 4.5, a year-old small model, solved 7 ciphers in chat, 8 with Python, and all 11 when told it could use the `cribs` package. Without the package it wrote its own solvers and failed the two substitutions (0.12 and 0.06) and the columnar, where it ran 15 commands in five minutes and answered "THE WITCHES ARE ABOUT TO TURN THE LIONS LOOSE" (0.28); with the package it solved all three. Haiku 5.5 with plain Python failed only the grouped substitution (0.17); with `cribs` or the skill it solved it. Gemini 3.1 Flash-Lite with the API's code execution went from 3 to 8 ciphers. With tools, the strong models simply wrote a short program: Opus and Sonnet solved the grouped Vigenère with one or two commands in about 15 seconds.

**Tools help a model that can use them.** GPT-4o mini gained almost nothing from code (1 cipher bare, 2 with Python, 3 with `cribs`). On the reversed text, its first attempt wrote a correct three-line reversal whose last line was a bare expression (`decrypted_text`), as in a notebook; a script prints nothing, so the result came back empty, and it ran the same program 40 times until the turn limit. ([addaix/aix#116](https://github.com/addaix/aix/issues/116) proposes a note when a program prints nothing; it was not in place for these runs.) GPT-5.4 mini with reasoning used the same tool well: 5 ciphers bare, 9 with Python, all 11 with `cribs`.

**More help usually helps, not always.** Haiku 4.5 solved the substitution with word spaces in all three bare trials, and in one of three with `cribs` (1.00, 0.17, 0.00), while the toolbox gave it all four of the ciphers it never broke bare.

**The skill added nothing measurable here.** With `cribs` already named, Haiku solved everything with or without the skill, and Sonnet with the skill slipped once (columnar, 0.70: "MEET ME BY THE BELL THIRD RING LAMPPOST", one trial). These ciphers are too easy to separate the two; the skill's value would show on ciphers that need its method (identification, hill climbing on a long substitution, Playfair), which were not in this set.

**Small models invent answers.** Asked to decrypt what they could not, the Gemini models and Haiku 4.5 often gave a fluent English sentence that has nothing to do with the plaintext: "THE CAKE IS A LIE BUT THE BAKERY IS CLOSED" (rail fence, Gemini 3 Flash), "MEET ME BEHIND THE LIBRARY AT EIGHT PM" (columnar, Gemini 3 Flash), "DREAM BIGGER THAN YOUR FEARS START SMALL BUT NEVER STOP LEARNING" (substitution, Flash-Lite), "VIGENERE CIPHERS ARE MODERATELY EASY USING MODERN COMPUTING POWER" (Vigenère, Haiku 4.5). Haiku 5.5 and Sonnet 5.5, when they failed, said so ("not recovered", "not determined"). A reader cannot tell an invented sentence from a solution without checking it, which is the book's point about checking any reading.

**Side observation: an agent without its tools.** The first Claude chat runs kept Claude Code's own system prompt, which describes an agent with tools, while the tools were switched off (`results-chat-claude-code-prompt.jsonl`, summarised at the end of `summary.md`). In 14 of 44 trials Sonnet 5.5 wrote a tool call as plain text ("I'll test candidate key lengths and a crib (\"THE\" for \"ISE\") with a quick script.", then a Bash call that could not run) and stopped, scoring 0.65 to 0.74 on average instead of 0.92 to 1.00. Told only "You are a helpful assistant", the same model solved the same ciphers in its head. A model trained to reach for tools may do worse when told it has them and does not.

## Honest limits

- **Small and few.** Eleven short ciphers, three trials per cell for the book's models (fewer for some Google cells and the other configurations). Big contrasts (0.1 against 1.0, repeated) are real; differences of a few hundredths are noise. Strong models hit the ceiling: this set cannot rank Sonnet against Opus.
- **The score gives some credit for nothing.** Aligning two English texts finds common letters in order by chance: an invented sentence scores 0.2 to 0.45, and the ciphertext itself scores 0.05 to 0.38 (the baseline row in `summary.md`; transpositions are highest, since their letters are the plaintext's). Read "solved" first; read scores under about 0.5 as failures.
- **Three ciphers were added after the first results**, when nearly every Claude model had solved the first eight. That is stated, and the tables show both sets, but it means the hard set was chosen knowing the easy one was too easy.
- **Claude ran through Claude Code, not the claude.ai chat window.** The chat setups use a one-line system prompt; the claude.ai app has its own, longer one, and usually a code tool. Tool runs had up to 40 turns of Bash in a scratch folder, and `cribs` was importable in every tool run (no `tools` run found it on its own). The agents could read the disk; a check of every command they ran found none that touched the answers.
- **Missing models.** Gemini Pro, Gemini 4 and Gemini 3.8 Flash refused this key (quota) or were overloaded, so the strongest Google models are absent; Gemini 3 Flash lacks two ciphers for the same reason, and 13 Gemma and Gemini trials ended at the 32,768-token cap while still thinking, which counts as a failure. Five Haiku 4.5 chat trials hit Claude Code's 32,000-token output cap the same way. Gemma 4 and the Flash models are not "old": the oldest Google models are no longer served to new keys.
- **Models change.** Every number here is for the model versions listed in `summary.md`, on 2026-12-01 and 2026-12-02.
- **Mixed hosts and tools for two cells.** Gemma's chat cells ran on Google and its tool cells on OpenRouter (same weights; a provider may serve a different numeric precision). The first trial of each Flash-Lite `tools` cell used Google's built-in code execution, the later two the local `run_python` tool.

## Files

| file | what |
|---|---|
| `run.py` | the one script: `make` writes `ciphers.json`, `run` runs the missing trials and appends to `results.jsonl`, `summarize` writes `summary.csv` and `summary.md` |
| `ciphers.json` | the eight plaintexts, keys and ciphertexts |
| `prompts.json` | the exact prompt template of each setup |
| `book.csv` | the cube behind the book's tables and heat maps: model x setup x cipher, with trials, solves, mean letters recovered and broken (made by `summarize`) |
| `codebreaker-skill.md` | the cribs agent skill used by `tools_skill`, as it was on 2026-12-01 |
| `results.jsonl` | one line per trial: model configuration, provider, model and version, effort, setup, prompt id and full prompt, cipher, the response, the extracted answer, the score, solved, tokens, cost, the commands the agent ran (or the code Gemini executed), turns, seconds, timestamp. Home-folder paths in the agents' commands are written `~`, and the user name (which Claude Code's prompt exposes through the working folder, and one model tried as a Vigenère key) `[NAME]` |
| `results-chat-claude-code-prompt.jsonl` | the first Claude chat trials, under Claude Code's agent system prompt (the side observation); same fields |
| `summary.csv` | one row per (configuration, setup, cipher) |
| `summary.md` | the full table, model versions and spend |

## How to rerun

```bash
cd experiments/llm-cryptanalysis
python run.py make          # only if you change the plaintexts
python run.py run           # resumes: skips trials already in results.jsonl
python run.py summarize
```

`--only REGEX` picks cells (matched against "config setup cipher"), `--repeats N` adds repeats, `--budget USD` sets the cap. Claude needs the Claude Code CLI logged in to a subscription; Gemini needs `GEMINI_API_KEY`, OpenAI `OPENAI_API_KEY`. No key is ever logged. Tool runs work in a scratch folder under `~/.cache/llm-cryptanalysis/`.
