# Release Pin Checker (OpenMinion agent)

Cortensor Hackathon #5 entry. An OpenMinion 0.1 agent that answers one question a release manager asks before an
upgrade: **wherever this project downloads a prebuilt release (a static library, a binary), is the file checked
against a pinned SHA-256, and do the pins match what GitHub reports for that release?**

It found a real gap on its first real target. In `gonka-ai/gonka` at `aa3c763` (the v0.2.17 upgrade branch), the
`gonka-ai/wasmvm v2.2.10-gonka.1` static libraries are pinned and checked in the Dockerfiles, but four Makefile
downloads skip the check and the Darwin archive has no pin. The same scan on the fix branch passes.

| Target | Verdict | Assets pinned | Download sites without a check |
|---|---|---|---|
| `gonka-ai/gonka@aa3c763` | FAIL | 2 of 3 | 4 (`inference-chain/Makefile:53, 261, 278, 297`) |
| `emilhuseyn/gonka@bugfix/libwasmvm-checksum-all-targets` | PASS | 3 of 3 | 0 |

Reports: [`reports/gonka-aa3c763ab814.md`](reports/gonka-aa3c763ab814.md), [`reports/gonka-bugfix_libwa.md`](reports/gonka-bugfix_libwa.md).
Upstream follow-up: gonka-ai/gonka#2036 (review comment) and gonka-ai/gonka#2291 (the fix).

## How it works

```
user: producer repo + tag, consumer repo + ref
  -> OpenMinion Agent (local model via an OpenAI-compatible endpoint)
       tool check_release_pins  (READ_ONLY, idempotent)
         - GitHub release API: asset names, sizes, SHA-256 digests, uploader, immutable flag
         - consumer tree at ref: Dockerfiles, Makefiles, *.mk, *.sh first, CI YAML last (up to 200 files)
         - variables that hold the release URL, followed through assignments and `print NAME` helpers
         - every curl/wget of those URLs, and whether a sha256sum -c / shasum -c / expected-hash compare follows
       tool write_report (fix bullets only)
         - verdict, asset table and unchecked lines are rendered from the scan by code
         - the model writes only the "suggested fixes" section
```

The split is deliberate. A 4B local model rewrote one checked line as unchecked when it wrote the whole report, so
facts now come from `pinscan.py` and the model only explains. See "What we learned".

## Run it

```bash
python -m venv .venv && .venv/Scripts/python -m pip install openminion   # Linux/macOS: .venv/bin/python
# A model behind an OpenAI-compatible endpoint. Tested: LM Studio, qwen/qwen3-4b, 16k context.
# demo/.openminion/agents.json points the `openai` provider at http://localhost:1234/v1.
set LMSTUDIO_API_KEY=lm-studio            # any value for LM Studio
set OPENMINION_HOME=%CD%\demo
.venv/Scripts/python agent.py gonka-ai/wasmvm v2.2.10-gonka.1 gonka-ai/gonka aa3c763ab814aa1af9694de76df6fe7dabd3ef50
```

Optional `GITHUB_TOKEN` raises the GitHub API rate limit. Any other OpenMinion provider works by changing the
config (`openminion setup --list-providers`).

## OpenMinion SDK workflow

`agent.py` builds one `Agent(instructions, tools, session_id, config_path)` per check. The session id is derived
from the consumer and ref, so re-running a check continues the same durable session. Both tools are declared
with `@tool(min_scope="READ_ONLY")`, which the default action policy runs without a confirmation prompt; the
report tool writes only inside `reports/` with a fixed file name.

## Building blocks tested

| Block | Used for | Result |
|---|---|---|
| `Agent` + `@tool` (Python SDK) | two tools, one turn | Works. Tool schemas from type hints and docstrings were picked up correctly. |
| Action policy, `min_scope="READ_ONLY"` | no prompts for read-only tools | Works as documented. |
| Provider config, `openai` adapter with a custom `base_url` | local LM Studio | Works; needs a dummy key env var. |
| `tool_call_strategy` hybrid / native | qwen3-4b | Both work once the session problem below is avoided. |
| Durable sessions (`session_id`) | re-runs per consumer/ref | Works, but see the timeout bug. |
| Turn timeout (`runtime.chat_turn_timeout_seconds`, default 90 s) | a 2-minute network tool | The turn is cut at 90 s, and the session cannot be used again. Reported: openminion/openminion#797. |
| `ProviderError` details | diagnosing the failure | The real cause (local transcript validation) is reported as a provider failure. Also in #797. |

## What we learned

1. **A timeout during a tool call poisons the session.** Every later run in that session fails with
   "Tool transcript invariant failed", even `run("hello")`. Minimal repro: `repro_timeout_session.py`
   (20 s turn limit, a 40 s tool). Filed as openminion/openminion#797 with a suggested fix (record the run as failed
   and append cancelled results for unfinished tool calls). A maintainer confirmed it on 19 Nov 2026 and the
   transcript cleanup is under review in openminion/openminion#801.
2. **The default 90 s chat turn budget is short for network tools.** Our scan first took about 120 s (200 files
   fetched one by one). The error does not name the config key; `runtime.chat_turn_timeout_seconds` is in the
   generated `agents.json` but easy to miss. We also made the tool fetch in parallel (now about 12 s).
3. **Let code own the facts, let the model explain.** With the full report in the model's hands, qwen3-4b listed
   a checked download as unchecked. Rendering the verdict and tables from the scan removed that class of error
   and left the model the part it is good at.
4. **Supply-chain sanity of the SDK itself.** Installing `openminion` pulls `sophiagraph` and `graphfakos`, and the
   `animations` extra names `unicode-animatio`. All three are published from the `openminion` GitHub organisation
   (checked on PyPI), so no typosquat, but the unusual names are worth a line in the install docs.

## Files

- `agent.py`: the OpenMinion agent and its two tools
- `pinscan.py`: deterministic scan (GitHub API, raw files, download-site detection)
- `repro_timeout_session.py`: minimal repro for openminion/openminion#797
- `reports/`: the two reports above and the raw scan of the last run

Prepared with AI assistance (Claude Code). Licence: Apache-2.0, same as OpenMinion.
