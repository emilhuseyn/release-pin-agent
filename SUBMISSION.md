# Submission text: Cortensor Hackathon #5

Drafted 17 Dec 2026 for DoraHacks hackathon 2418 (deadline 19 Dec 2026 11:59 UTC+4): the pull request to the
hackathon repository, the DoraHacks BUIDL fields and the video description. `<...>` marks links that exist only after
publishing. Order: repo public, video uploaded, BUIDL created, PR opened, PR link added to the BUIDL.

YouTube title: `Release Pin Checker: an OpenMinion agent on a local 4B model (Cortensor Hackathon #5)`
YouTube description:

```
Does every build path verify the binaries it downloads? Release Pin Checker is an OpenMinion 0.1 agent on a local
qwen3-4b model that compares a GitHub release's SHA-256 digests with the pins and download sites in a project.
The video is rendered from the real run output of 17 Dec 2026 (stdout and OpenMinion session events); captions only.
Code, reports and run transcripts: https://github.com/emilhuseyn/release-pin-agent
```

## 1. Hackathon PR

**Repository:** https://github.com/cortensor/community-projects. The DoraHacks page never filled in the
"dedicated Hackathon #5 repository" URL; this repo is where the Hackathon #5 PRs go (60+ open PRs titled
`[Hackathon #5] ...`, e.g. #234, #231, #218, #217; none merged or commented yet).

**Expected format** (repo README plus the existing Hackathon #5 PRs):

- one folder per project: `apps/<name>/` or `tools/<name>/` (we use `tools/release-pin-checker/`);
- in it `README.md`, `STATUS.md`, `RELEASE.md`, `PROJECTS.yml`, `LICENSE`, and the code;
- branch from a fork: the README asks for `dev-<userid>` (here `dev-emilhuseyn`), PR into `main`;
- title pattern: `[Hackathon #5] feat(<apps|tools>): add <name> (<version>, <licence>, openminion==<version>)`.

**Licence:** the repository README asks projects to comply with its MIT licence. This project is Apache-2.0, the same
as OpenMinion, as other Hackathon #5 entries are (#234, #186); the PR says so.

**Commands** (the fork is a public repository on the author's account):

```bash
gh repo fork cortensor/community-projects --clone=false
git clone https://github.com/emilhuseyn/community-projects.git cp-hackathon5
cd cp-hackathon5 && git checkout -b dev-emilhuseyn
mkdir -p tools/release-pin-checker
git -C ../release-pin-agent archive HEAD | tar -x -C tools/release-pin-checker     # tracked files only
rm tools/release-pin-checker/SUBMISSION.md                                          # submission text, not part of the project
git add tools/release-pin-checker
git commit -m "[Hackathon #5] feat(tools): add release-pin-checker (v0.2.0)"
git push -u origin dev-emilhuseyn
gh pr create -R cortensor/community-projects --base main --head emilhuseyn:dev-emilhuseyn \
  --title "[Hackathon #5] feat(tools): add release-pin-checker (v0.2.0, Apache-2.0, openminion==0.1.27)" \
  --body-file pr-body.md
```

(Adjust `../release-pin-agent` to the real path.)

**PR body** (`pr-body.md`; fill the two links):

```markdown
`tools/release-pin-checker/`: an OpenMinion 0.1 agent that checks whether a project's build verifies the GitHub
release binaries it downloads. It compares the release's SHA-256 digests with the pins in the consumer repo and finds
every curl/wget of the release that is not followed by a checksum check.

- Source repository: https://github.com/emilhuseyn/release-pin-agent
- BUIDL: <DoraHacks BUIDL URL>
- Demo video (2:46, rendered from the real run output, captions only): <YouTube URL>

## Result

On its first real target it found a gap in the Gonka chain: at `gonka-ai/gonka@aa3c763` four Makefile downloads of
the `gonka-ai/wasmvm v2.2.10-gonka.1` static libraries skip the checksum check and the Darwin archive has no pin
(verdict FAIL). The head of the fix PR, gonka-ai/gonka#2291, passes. Reports and run transcripts are in the folder.

## OpenMinion SDK workflow

`Agent(instructions, tools, session_id, config_path)` with two `@tool(min_scope="READ_ONLY")` functions: the action
policy runs them without a prompt. A local `qwen/qwen3-4b` (LM Studio, `openai` adapter) plans the calls:
`check_release_pins` (deterministic scan) then `write_report`. Code renders the verdict and tables; the model writes
only the fix bullets, and the report adds any problem the model missed. One durable session per consumer/ref.

## Building blocks tested (details in README)

- Works: `Agent` + `@tool` schemas, READ_ONLY action policy, `openai` adapter with a custom `base_url`, durable
  sessions, `AgentRunResult.metadata` error details. 15 turns, 30 of 30 tool calls succeeded on 0.1.27.
- Did not: the closure judge voided 4 of 15 finished turns (`closure judgment unavailable`; openminion#1119, #1152)
  while `run_state` stayed `completed` (#1207). A two-tool turn costs 6-7 model calls; fact extraction, the
  freshness classifier and the judge take 15-21 s of a 32-45 s turn on a 4B model.

## Bug report

openminion/openminion#797 (ours): a turn timeout during a tool call poisoned the session on 0.1.23. Steps, expected,
actual and evidence are in the README. The fix, openminion#801, was written by LBCron and merged into `dev` as
`a71db39`; we claim no fix-PR bonus. We re-tested on 0.1.27: fixed, with one leftover `recovery_failed` warning
(described in the README).

## Checklist

- [x] OpenMinion 0.1 SDK is the runtime of the agent (`openminion==0.1.27`)
- [x] One useful, repeatable workflow: `python agent.py <producer> <tag> <consumer> <ref>`
- [x] Real model-backed run, shown in the demo video; transcripts in `runs/`
- [x] Public source repository, README with setup and run instructions
- [x] Short explanation of the SDK workflow
- [x] One working example (`demo.cmd`) and a 1-5 minute demo video
- [x] Building Blocks Tested and What We Learned notes (README)
- [x] Bug report with steps, expected, actual and evidence
- [x] Apache-2.0 licence (same as OpenMinion); no secrets, API keys or private data

Prepared with AI assistance (Claude Code); the runs were made on our machine.
```

## 2. DoraHacks BUIDL

Submit from https://dorahacks.io/hackathon/2418/detail ("Submit Build"), account `emilhuseyn`.

- **BUIDL name:** Release Pin Checker
- **Logo:** `assets/logo.png` (512x512)
- **One-line / vision:** An OpenMinion agent on a local 4B model that checks whether a build verifies the release
  binaries it downloads, and found a real gap in the Gonka chain.
- **Category / track:** AI agent; Cortensor Hackathon #5 (single track)
- **Is this an AI agent:** yes
- **GitHub:** https://github.com/emilhuseyn/release-pin-agent
- **Demo video:** <YouTube URL>
- **Website:** none (use the GitHub link if the form requires one)
- **Tags / tech:** OpenMinion, Python, LM Studio, Qwen3-4B, supply-chain security, GitHub API, SHA-256
- **Team:** solo (emilhuseyn)
- **Hackathon PR:** <community-projects PR URL> (add after step 4)

**Description (markdown):**

```markdown
## Release Pin Checker

Before you ship, does every build path verify the binaries it downloads? Release Pin Checker is an agent on the
OpenMinion 0.1 Python SDK that answers this for any GitHub release and any project that downloads it. It runs on a
local `qwen/qwen3-4b` through LM Studio.

**What it does.** For a release (producer repo + tag) and a consumer (repo + ref) it reads the release's SHA-256
digests from GitHub, scans the consumer's Dockerfiles, Makefiles and scripts, follows the variables that hold the
release URL, and reports every download that is not followed by a checksum check and every used asset with no pin.

**Real result.** On `gonka-ai/gonka@aa3c763` it found four Makefile downloads of the `gonka-ai/wasmvm` static
libraries without a checksum check and an unpinned Darwin archive (FAIL). The head of the fix PR,
gonka-ai/gonka#2291, passes.

**How it uses OpenMinion.** `Agent` with two `@tool(min_scope="READ_ONLY")` tools that the action policy runs without
prompts, the `openai` adapter pointed at a local server, and one durable session per check. Code owns the facts: the
verdict and tables are rendered from the scan, the model writes the fixes, and the report adds any problem the model
missed. In our runs the 4B model miscounted the unchecked downloads in its own summary; the report stayed right.

**Building blocks and findings.**
- openminion/openminion#797 (reported by us): a turn timeout during a tool call poisoned the session on 0.1.23.
  Fixed by LBCron in #801; we re-tested it on 0.1.27 (fixed, one leftover warning).
- On 0.1.27 the closure judge voided 4 of 15 finished turns (openminion#1119, #1152) and `run_state` still said
  `completed` (#1207); the agent detects this and exits 1.
- A two-tool turn costs 6-7 model calls; three runtime calls take 15-21 s of a 32-45 s turn on a 4B model. We suggest
  per-Agent switches for fact extraction, the freshness classifier and the closure judge.

Setup, run instructions, the full Building Blocks Tested and What We Learned notes, the bug report, run transcripts
and SDK event timelines are in the repository.
```
